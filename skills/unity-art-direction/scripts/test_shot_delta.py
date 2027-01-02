"""Synthetic original inputs only. Run: python3 -m unittest discover -s path/to/scripts"""
import copy
import json
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

from shot_delta import analyze

HERE = Path(__file__).resolve().parent
EXAMPLE = HERE.parent / "examples"
SPEC = json.loads((EXAMPLE / "shot-contract.json").read_text())
OBS = json.loads((EXAMPLE / "shot-observed.json").read_text())


def board(defects=(), w=160, h=100):
    rgba = bytearray()
    for y in range(h):
        for x in range(w):
            if y < 28:  # Dark-to-lit edge across one matte receiver.
                left, width = (82,39) if "edge" in defects else (42,15)
                v = int(36 + 163 * min(1,max(0,(x-left)/width)))
                if "ambiguous" in defects and 68 <= x < 97:
                    v = 36
                if "flat" in defects:
                    v = 135
                c = [v]*3
            elif y < 57:  # Smooth light pool, near at left.
                v = (186 - x//7) if "lamp" in defects else (201 - x)
                c = [v]*3
            else:
                grain = 0 if "smooth" in defects else (1 if (x + 3*y)%7 < 3 else -1)*47
                c = [max(0,min(255,k+grain)) for k in ([141,77,59] if "tint" in defects else [48,105,173])]
                tip = 49 if "shape" in defects else 40
                if 8 <= x <= tip and 85 <= y <= 89:
                    c = [238,238,238]
            if "offsite" in defects and x>151 and y>93:
                c = [255,0,0]
            rgba.extend((*c,255))
    return w,h,bytes(rgba)


def png(path, frame):
    w,h,rgba = frame
    def chunk(tag, b):
        return struct.pack(">I",len(b))+tag+b+struct.pack(">I",zlib.crc32(tag+b)&0xffffffff)
    rows = b"".join(b"\0"+rgba[y*w*4:(y+1)*w*4] for y in range(h))
    path.write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,6,0,0,0))
                     + chunk(b"IDAT",zlib.compress(rows))+chunk(b"IEND",b""))


def metrics(report):
    return {r["metric"]:r for r in report["deltas"]}


class ShotComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.good = board()

    def compare(self, altered=(), obs=OBS):
        return analyze(self.good,board(altered),SPEC,obs)

    def test_self_and_unmeasured_changes_are_not_global_grades(self):
        for defects in [(),("offsite",)]:
            r = self.compare(defects)
            self.assertFalse(r["unmeasurable"])
            self.assertEqual(len(metrics(r)),9)
            self.assertTrue(all(v["error_in_tolerances"]==0 for v in r["deltas"]))

    def test_one_cause_per_region_and_order(self):
        for defect, keys in [("edge",{"edge","width"}),("lamp",{"levels"}),
                            ("tint",{"rgb"}),("smooth",{"grain1","grain4","spread"})]:
            with self.subTest(defect=defect):
                r = self.compare((defect,))
                failed = {k for k,v in metrics(r).items() if v["outside"]}
                self.assertTrue(keys <= failed,failed)
                self.assertTrue(not ({"edge","width","levels","xy"}-keys) & failed,failed)
                ranking = [v["error_in_tolerances"] for v in r["deltas"]]
                self.assertEqual(ranking,sorted(ranking,reverse=True))
        moved = self.compare(("shape",),{"peg/right-tip":[49/159,87/99]})
        self.assertAlmostEqual(metrics(moved)["xy"]["delta"][0],9/159,places=5)
        self.assertTrue(metrics(moved)["xy"]["outside"])

    def test_mixed_colour_and_one_spot_outlier(self):
        w,h,buf = self.good
        buf = bytearray(buf)
        i = 4*(76*w+95)
        buf[i:i+4] = b"\xff\xff\xff\xff"
        r = analyze(self.good,(w,h,bytes(buf)),SPEC,OBS)
        self.assertFalse(any(v["outside"] for v in r["deltas"]))

    def test_shadow_low_contrast_and_multiple_edges_abstain(self):
        for defect in ("flat","ambiguous"):
            r = self.compare((defect,))
            self.assertNotIn("edge",metrics(r))
            self.assertEqual(r["unmeasurable"][0]["name"],"cast-shadow")

    def test_missing_landmark_and_too_dark_near_anchor(self):
        w,h,buf = self.good
        buf = bytearray(buf)
        for y in range(38,45):
            for x in range(14,24):
                i = 4*(y*w+x)
                buf[i:i+4] = bytes([0,0,0,255])
        r = analyze(self.good,(w,h,bytes(buf)),SPEC,{})
        self.assertEqual({q["name"] for q in r["unmeasurable"]},{"peg/right-tip","light-pool"})

    def test_mismatch_and_malformed_contract(self):
        with self.assertRaisesRegex(ValueError,"dimensions"):
            analyze(self.good,(161,100,b""),SPEC,OBS)
        for change in (lambda s: s["probes"][1].update(rect=[0,0,2,1]),
                       lambda s: s["probes"][1].update(rect=[.5,.5,.5,.5]),
                       lambda s: s["probes"][1].update(tolerance={"size":.1}),
                       lambda s: s["probes"][0].update(tolerance={"xy":0}),
                       lambda s: s["probes"][0].update(xy=[True,0.2])):
            spec = copy.deepcopy(SPEC)
            change(spec)
            with self.assertRaises(ValueError):
                analyze(self.good,self.good,spec,OBS)
        with self.assertRaisesRegex(ValueError,"unknown"):
            analyze(self.good,self.good,SPEC,{"typo":[0,0]})

    def test_artist_entrypoint_good_bad_and_invalid_alpha(self):
        with tempfile.TemporaryDirectory() as td:
            a,b = Path(td)/"ref.png",Path(td)/"render.png"
            png(a,self.good)
            cmd = [sys.executable,str(HERE/"shot_delta.py"),str(a),str(b),
                   str(EXAMPLE/"shot-contract.json"),str(EXAMPLE/"shot-observed.json")]
            for defects, n in [((),0),(("lamp","edge"),3)]:
                png(b,board(defects))
                p = subprocess.run(cmd,capture_output=True,text=True)
                self.assertEqual(p.returncode,0,p.stderr)
                self.assertEqual(sum(r["outside"] for r in json.loads(p.stdout)["deltas"]),n)
            w,h,raw = self.good
            png(b,(w,h,raw[:3]+b"\x7f"+raw[4:]))
            bad = subprocess.run(cmd,capture_output=True,text=True)
            self.assertEqual(bad.returncode,2)
            self.assertIn("non-opaque",bad.stderr)


if __name__=="__main__":
    unittest.main()

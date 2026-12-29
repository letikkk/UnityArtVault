"""Unit tests for the UnityArtVault hybrid router and vault validator.

Written before _tools/vault.py and _tools/build_index.py (TDD).
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parents[2]
TOOLS_DIR = VAULT_ROOT / "_tools"
sys.path.insert(0, str(TOOLS_DIR))


def write_note(base: Path, rel: str, title_fm: str, tags: list[str], tldr: list[str], body: str) -> Path:
    path = base / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    tldr_block = "\n".join(f"- {line}" for line in tldr)
    tag_str = ", ".join(tags)
    content = (
        f"---\n"
        f"title: {title_fm}\n"
        f"tags: [{tag_str}]\n"
        f"status: verified\n"
        f"---\n\n"
        f"<!-- tldr:start -->\n{tldr_block}\n<!-- tldr:end -->\n\n"
        f"{body}\n"
    )
    path.write_text(content, encoding="utf-8")
    return path


class TestVaultRouter(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.vault = self.root / "vault"
        self.upstream = self.vault / "_upstream" / "sample-pack"
        self.unity_refs = self.root / "unity_refs" / "urp-postprocessing"
        self.lihfolk = self.root / "lihfolk" / "14 3D Modeling"

        write_note(
            self.vault,
            "02 PSX/PSX Wet Asphalt Shader.md",
            "PSX Wet Asphalt Shader",
            ["psx", "shader", "urp", "wet"],
            [
                "Snap clip-space XY to a 160-240 grid for vertex jitter.",
                "Use a 128x128 puddle mask with Smoothness 0.85 inside puddles.",
            ],
            "# PSX Wet Asphalt Shader\n\n## Vertex Snapping\nSnap vertex coordinates carefully.\n\n## Common Mistakes\nDo not apply affine warp on ground roads.\n",
        )
        write_note(
            self.vault,
            "05 Characters/Humanoid Rig Export.md",
            "Humanoid Rig Export",
            ["blender", "rig", "fbx", "humanoid"],
            [
                "Apply Rotation and Scale before FBX export.",
                "Keep max 4 bone influences per vertex for Unity skinning.",
            ],
            "# Humanoid Rig Export\n\n## Bone Limits\nKeep DEF bones only.\n",
        )
        (self.vault / "SYMPTOMS.md").write_text(
            "# Symptoms\n\n"
            "- Texture slides wildly on long street walls | [[PSX Wet Asphalt Shader]]\n"
            "- Character elbows collapse during bend | [[Humanoid Rig Export]]\n",
            encoding="utf-8",
        )

        # Simulated upstream open-source pack SKILL.md
        skill_dir = self.upstream / "skills" / "blender-retopo"
        skill_dir.mkdir(parents=True, exist_ok=True)
        (skill_dir / "SKILL.md").write_text(
            "---\nname: blender-retopo\ndescription: Clean quad retopology workflow for game meshes\n---\n\n"
            "# Blender Retopology\n\nKeep clean edge loops around joints.\n",
            encoding="utf-8",
        )

        # Simulated official Unity plugin reference (<name>/<name>.md real layout)
        self.unity_refs.mkdir(parents=True, exist_ok=True)
        (self.unity_refs / "urp-postprocessing.md").write_text(
            "---\nname: urp-postprocessing\ndescription: Configure URP volume post-processing bloom and tonemapping\n---\n\n"
            "# URP Post Processing\n\nUse ACES tonemapping and conservative bloom threshold.\n",
            encoding="utf-8",
        )

        # Simulated optional read-only LihFolk folder
        self.lihfolk.mkdir(parents=True, exist_ok=True)
        (self.lihfolk / "Silhouette Readability.md").write_text(
            "---\ntags: [modeling, silhouette]\n---\n\n"
            "<!-- tldr:start -->\n- Test hero props as pure black silhouettes at camera distance.\n<!-- tldr:end -->\n\n"
            "# Silhouette Readability\n\nBig, medium, small shape hierarchy.\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.tmp.cleanup()

    def test_search_ranks_native_psx_note_first(self):
        import vault as v

        idx = v.build_search_index(
            vault_root=self.vault,
            unity_refs_root=self.unity_refs.parent,
            lihfolk_root=self.lihfolk.parent,
            include_lihfolk=True,
        )
        hits = v.search(idx, "wet asphalt puddle shader", k=5)
        self.assertGreaterEqual(len(hits), 1)
        self.assertEqual(hits[0]["title"], "PSX Wet Asphalt Shader")
        self.assertEqual(hits[0]["source"], "native")

    def test_symptom_query_finds_linked_note(self):
        import vault as v

        idx = v.build_search_index(
            vault_root=self.vault,
            unity_refs_root=self.unity_refs.parent,
            lihfolk_root=None,
            include_lihfolk=False,
        )
        hits = v.search(idx, "texture slides wildly street walls", k=3)
        self.assertGreaterEqual(len(hits), 1)
        self.assertEqual(hits[0]["title"], "PSX Wet Asphalt Shader")

    def test_hybrid_search_finds_upstream_unity_and_lihfolk(self):
        import vault as v

        idx = v.build_search_index(
            vault_root=self.vault,
            unity_refs_root=self.unity_refs.parent,
            lihfolk_root=self.lihfolk.parent,
            include_lihfolk=True,
        )
        up_hits = v.search(idx, "quad retopology edge loops", k=3)
        self.assertTrue(any(h["source"] == "upstream:sample-pack" for h in up_hits))

        unity_hits = v.search(idx, "aces tonemapping bloom volume", k=3)
        self.assertTrue(any(h["source"] == "unity-official" for h in unity_hits))

        lf_hits = v.search(idx, "pure black silhouette hierarchy", k=3)
        self.assertTrue(any(h["source"] == "lihfolk-local" for h in lf_hits))

    def test_lihfolk_disabled_excludes_lihfolk_entries(self):
        import vault as v

        idx = v.build_search_index(
            vault_root=self.vault,
            unity_refs_root=None,
            lihfolk_root=self.lihfolk.parent,
            include_lihfolk=False,
        )
        self.assertFalse(any(d["source"] == "lihfolk-local" for d in idx["docs"]))

    def test_read_section_extracts_exact_heading(self):
        import vault as v

        idx = v.build_search_index(
            vault_root=self.vault,
            unity_refs_root=None,
            lihfolk_root=None,
            include_lihfolk=False,
        )
        text = v.read_section(idx, "PSX Wet Asphalt Shader", "Common Mistakes")
        self.assertIn("Do not apply affine warp", text)
        self.assertNotIn("Snap vertex coordinates", text)

    def test_list_sections_returns_h2_headings(self):
        import vault as v

        idx = v.build_search_index(
            vault_root=self.vault,
            unity_refs_root=None,
            lihfolk_root=None,
            include_lihfolk=False,
        )
        sections = v.list_sections(idx, "PSX Wet Asphalt Shader")
        self.assertEqual(sections, ["Vertex Snapping", "Common Mistakes"])

    def test_cli_json_output(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(TOOLS_DIR / "vault.py"),
                "--vault-root",
                str(self.vault),
                "--no-lihfolk",
                "--no-unity-refs",
                "--json",
                "wet asphalt puddle",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertIn("results", data)
        self.assertEqual(data["results"][0]["title"], "PSX Wet Asphalt Shader")


class TestBuildIndexAndValidator(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.vault = Path(self.tmp.name) / "vault"
        write_note(
            self.vault,
            "01 Basics/Good Note.md",
            "Good Note",
            ["basics"],
            ["Always keep ASCII hyphens in docs."],
            "# Good Note\n\n## Details\nClean ASCII text with hyphen - ok.\n",
        )

    def tearDown(self):
        self.tmp.cleanup()

    def test_validator_detects_unicode_dash(self):
        import build_index as bi

        bad = self.vault / "01 Basics" / "Bad Dash.md"
        bad.write_text(
            "---\ntitle: Bad Dash\ntags: [bad]\nstatus: draft\n---\n\n"
            "<!-- tldr:start -->\n- Test \u2014 em dash\n<!-- tldr:end -->\n\n# Bad\n",
            encoding="utf-8",
        )
        issues = bi.validate_vault(self.vault)
        self.assertTrue(any("unicode-dash" in msg for msg in issues))

    def test_validator_detects_broken_wikilink(self):
        import build_index as bi

        bad = self.vault / "01 Basics" / "Broken Link.md"
        bad.write_text(
            "---\ntitle: Broken Link\ntags: [bad]\nstatus: draft\n---\n\n"
            "<!-- tldr:start -->\n- Links to [[Does Not Exist]].\n<!-- tldr:end -->\n\n# Broken\n",
            encoding="utf-8",
        )
        issues = bi.validate_vault(self.vault)
        self.assertTrue(any("broken-wikilink" in msg for msg in issues))

    def test_build_index_generates_index_slim(self):
        import build_index as bi

        out = bi.generate_index_slim(self.vault)
        self.assertIn("Good Note", out)
        self.assertIn("Always keep ASCII hyphens", out)
        self.assertTrue((self.vault / "INDEX_SLIM.md").exists())

    def test_validator_detects_unicode_minus_sign(self):
        import build_index as bi

        bad = self.vault / "01 Basics" / "Bad Minus.md"
        bad.write_text(
            "---\ntitle: Bad Minus\ntags: [bad]\nstatus: draft\n---\n\n"
            "<!-- tldr:start -->\n- Test \u2212 minus sign\n<!-- tldr:end -->\n\n# Bad\n",
            encoding="utf-8",
        )
        issues = bi.validate_vault(self.vault)
        self.assertTrue(any("unicode-dash" in msg and "U+2212" in msg for msg in issues))

    def test_validator_detects_missing_tags_and_status(self):
        import build_index as bi

        bad = self.vault / "01 Basics" / "Missing Meta.md"
        bad.write_text(
            "---\ntitle: Missing Meta\n---\n\n"
            "<!-- tldr:start -->\n- Missing tags and status.\n<!-- tldr:end -->\n\n# Meta\n",
            encoding="utf-8",
        )
        issues = bi.validate_vault(self.vault)
        self.assertTrue(any("missing-frontmatter-tags" in msg for msg in issues))
        self.assertTrue(any("missing-frontmatter-status" in msg for msg in issues))


class TestRouterRegressions(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.vault = self.root / "vault"
        self.unity_refs = self.root / "unity_refs"

        write_note(
            self.vault,
            "04 Blender/Modular Foliage and Alpha Cards.md",
            "Modular Foliage and Alpha Cards",
            ["foliage", "blender", "tree", "alpha"],
            ["Use alpha cards for foliage canopy silhouettes."],
            "# Modular Foliage and Alpha Cards\n\nBuild tree canopies from alpha cards.\n",
        )
        write_note(
            self.vault,
            "05 Characters/Blender Rigify and Mixamo to Unity Humanoid.md",
            "Blender Rigify and Mixamo to Unity Humanoid",
            ["blender", "rig", "rigify", "humanoid"],
            ["Export DEF bones only for Unity Humanoid rigs."],
            "# Blender Rigify and Mixamo to Unity Humanoid\n\nHumanoid bone mapping.\n",
        )
        write_note(
            self.vault,
            "07 QA/Multi-Genre Art Direction Profiles.md",
            "Multi-Genre Art Direction Profiles",
            ["genres", "profiles", "art-direction"],
            ["Pick one genre art direction profile before modeling."],
            "# Multi-Genre Art Direction Profiles\n\nSix genre art profiles.\n",
        )
        write_note(
            self.vault,
            "08 Gameplay/Cinemachine 3 Camera Architecture.md",
            "Cinemachine 3 Camera Architecture",
            ["cinemachine", "camera", "rig", "unity6"],
            ["Use CinemachineCamera blends and Impulse for camera rigs."],
            "# Cinemachine 3 Camera Architecture\n\nCamera rig setup with CinemachineDeoccluder.\n",
        )
        write_note(
            self.vault,
            "08 Gameplay/AI Navigation and Behavior Trees.md",
            "AI Navigation and Behavior Trees",
            ["ai", "navmesh", "behavior", "tree", "hfsm"],
            ["Use NavMeshSurface with Unity Behavior trees and HFSMs."],
            "# AI Navigation and Behavior Trees\n\nBehavior tree and blend tree decision notes.\n",
        )
        write_note(
            self.vault,
            "04 Blender/Geometry Nodes for Game Assets.md",
            "Geometry Nodes for Game Assets",
            ["blender", "geometry", "nodes", "procedural"],
            ["Realize instances and convert attributes before Unity export."],
            "# Geometry Nodes for Game Assets\n\nProcedural geometry nodes baking.\n",
        )
        write_note(
            self.vault,
            "10 UI/Unity 6 UI Toolkit Runtime.md",
            "Unity 6 UI Toolkit Runtime",
            ["ui", "toolkit", "uxml", "uss"],
            ["Author runtime UI with UXML, USS, and Panel Renderer."],
            "# Unity 6 UI Toolkit Runtime\n\nUI Toolkit data binding guide.\n",
        )
        write_note(
            self.vault,
            "10 UI/Game Accessibility Standards.md",
            "Game Accessibility Standards",
            ["accessibility", "wcag", "xag", "subtitles"],
            ["Meet WCAG 2.2 contrast ratios and XAG v3.2 standards."],
            "# Game Accessibility Standards\n\nContrast, remapping, and subtitles.\n",
        )
        write_note(
            self.vault,
            "11 Profiling/Unity 6 CPU GPU Profiling and RenderDoc.md",
            "Unity 6 CPU GPU Profiling and RenderDoc",
            ["profiling", "profiler", "renderdoc", "gpu", "memory"],
            ["Triage CPU vs GPU frame time using Profiler and RenderDoc."],
            "# Unity 6 CPU GPU Profiling and RenderDoc\n\nProfiling timeline and RenderDoc captures.\n",
        )

        # Simulated awesome-gamedev-agent-skills with multiline YAML and non-Unity engines
        ag = self.vault / "_upstream" / "awesome-gamedev-agent-skills" / "skills"
        for rel, desc, body in (
            ("godot/godot-shaders/SKILL.md", ">\n  Godot 4 shading language guide\n  for canvas and spatial shaders.", "# Godot Shaders\n\nShader code.\n"),
            ("unreal/unreal-cpp-gameplay/SKILL.md", ">-\n  Unreal Engine 5 C++ gameplay\n  framework patterns.", "# Unreal Gameplay\n\nAActor.\n"),
            ("unity/unity-csharp-scripting/SKILL.md", ">\n  Unity 6 C# MonoBehaviour and\n  lifecycle scripting guide.", "# Unity C# Scripting\n\nAwake and Start.\n"),
            ("disciplines/game-feel/SKILL.md", "|-\n  Juice, hitstop, and camera\n  shake feedback patterns.", "# Game Feel\n\nHitstop tuning.\n"),
        ):
            p = ag / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            name = p.parent.name
            p.write_text(f"---\nname: {name}\ndescription: {desc}\n---\n\n{body}", encoding="utf-8")

        # Simulated unity-official skill with nested references/*.md and SECURITY.md
        ui_dir = self.unity_refs / "create-ui"
        refs_dir = ui_dir / "references"
        refs_dir.mkdir(parents=True, exist_ok=True)
        (ui_dir / "create-ui.md").write_text(
            "---\nname: create-ui\ndescription: >-\n  Build Unity UI Toolkit interfaces\n  in Unity 6.7.\n---\n\n# Create UI\n\nOverview.\n",
            encoding="utf-8",
        )
        (refs_dir / "uitk-testing.md").write_text(
            "# UI Toolkit Testing\n\n## Mock HUD Verification\nAssert button states.\n",
            encoding="utf-8",
        )
        (refs_dir / "SECURITY.md").write_text(
            "# Security Policy\n\n## Reporting Vulnerabilities\nDo not index me.\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.tmp.cleanup()

    def test_multiline_yaml_description_parsed(self):
        import vault as v

        folded, _ = v.parse_frontmatter("---\nname: test\ndescription: >\n  Line one\n  line two.\ntags: [a]\n---\n\nBody")
        self.assertEqual(folded["description"], "Line one line two.")
        stripped, _ = v.parse_frontmatter("---\nname: test\ndescription: >-\n  Alpha\n  beta.\n---\n\nBody")
        self.assertEqual(stripped["description"], "Alpha beta.")
        literal, _ = v.parse_frontmatter("---\nname: test\ndescription: |-\n  First\n  second.\n---\n\nBody")
        self.assertEqual(literal["description"], "First second.")

        idx = v.build_search_index(self.vault, self.unity_refs, None, include_lihfolk=False)
        unity_doc = next(d for d in idx["docs"] if d["source"] == "unity-official")
        self.assertEqual(unity_doc["tldr"], ["Build Unity UI Toolkit interfaces in Unity 6.7."])
        cs_doc = next(d for d in idx["docs"] if d["title"] == "unity-csharp-scripting")
        self.assertEqual(cs_doc["tldr"], ["Unity 6 C# MonoBehaviour and lifecycle scripting guide."])

    def test_profiling_does_not_collide_with_profiles(self):
        import vault as v

        idx = v.build_search_index(self.vault, self.unity_refs, None, include_lihfolk=False)
        hits = v.search(idx, "profiling", k=3)
        self.assertEqual(hits[0]["title"], "Unity 6 CPU GPU Profiling and RenderDoc")
        self.assertNotEqual(hits[0]["title"], "Multi-Genre Art Direction Profiles")

    def test_tree_queries_not_hijacked_by_foliage(self):
        import vault as v

        idx = v.build_search_index(self.vault, self.unity_refs, None, include_lihfolk=False)
        for q in ("behavior tree", "blend tree"):
            hits = v.search(idx, q, k=3)
            self.assertEqual(hits[0]["title"], "AI Navigation and Behavior Trees", msg=f"query={q}")
            self.assertNotEqual(hits[0]["title"], "Modular Foliage and Alpha Cards", msg=f"query={q}")

    def test_camera_rig_not_hijacked_by_humanoid_rig(self):
        import vault as v

        idx = v.build_search_index(self.vault, self.unity_refs, None, include_lihfolk=False)
        hits = v.search(idx, "camera rig", k=3)
        self.assertEqual(hits[0]["title"], "Cinemachine 3 Camera Architecture")

    def test_non_unity_awesome_skills_filtered(self):
        import vault as v

        idx = v.build_search_index(self.vault, self.unity_refs, None, include_lihfolk=False)
        titles = {d["title"] for d in idx["docs"] if d["source"] == "upstream:awesome-gamedev-agent-skills"}
        self.assertNotIn("godot-shaders", titles)
        self.assertNotIn("unreal-cpp-gameplay", titles)
        self.assertIn("unity-csharp-scripting", titles)
        self.assertIn("game-feel", titles)

    def test_nested_unity_official_headings_folded_without_bloat(self):
        import vault as v

        idx = v.build_search_index(self.vault, self.unity_refs, None, include_lihfolk=False)
        unity_docs = [d for d in idx["docs"] if d["source"] == "unity-official"]
        self.assertEqual(len(unity_docs), 1)
        joined_heads = " ".join(unity_docs[0]["heads"]).lower()
        self.assertIn("uitk testing", joined_heads)
        self.assertIn("mock hud verification", joined_heads)
        self.assertNotIn("security policy", joined_heads)
        self.assertNotIn("reporting vulnerabilities", joined_heads)
        hits = v.search(idx, "mock hud verification", k=2)
        self.assertEqual(hits[0]["source"], "unity-official")
        self.assertEqual(hits[0]["title"], "create-ui")

    def test_new_domain_synonyms_match_targets(self):
        import vault as v

        idx = v.build_search_index(self.vault, self.unity_refs, None, include_lihfolk=False)
        cases = (
            ("geonodes", "Geometry Nodes for Game Assets"),
            ("uitk", "Unity 6 UI Toolkit Runtime"),
            ("a11y", "Game Accessibility Standards"),
            ("renderdoc", "Unity 6 CPU GPU Profiling and RenderDoc"),
        )
        for q, expected in cases:
            hits = v.search(idx, q, k=2)
            self.assertGreaterEqual(len(hits), 1, msg=f"no hits for {q}")
            self.assertEqual(hits[0]["title"], expected, msg=f"query={q}")


class TestBilingualAndHardening(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.vault = self.root / "vault"
        self.unity_refs = self.root / "unity_refs"
        self.lihfolk = self.root / "lihfolk"

        write_note(
            self.vault,
            "00 Start Here.md",
            "Start Here",
            ["start", "guide"],
            ["Start here for trust hierarchy and vault routing."],
            "# Start Here\n\n## Trust Hierarchy\nNative notes first.\n",
        )
        write_note(
            self.vault,
            "05 Characters/Blender Rigify and Mixamo to Unity Humanoid.md",
            "Blender Rigify and Mixamo to Unity Humanoid",
            ["blender", "rig", "rigify", "humanoid"],
            ["Reparent Rigify DEF bones cleanly for Unity Humanoid rigs."],
            "# Blender Rigify and Mixamo to Unity Humanoid\n\nHumanoid bone mapping.\n",
        )
        write_note(
            self.vault,
            "08 Gameplay and CSharp Architecture/Unity 6 CSharp Architecture.md",
            "Unity 6 CSharp Architecture",
            ["unity", "6.7", "csharp", "awaitable", "asmdef"],
            ["Use C# Awaitable and asmdef boundaries in Unity 6.7 LTS."],
            "# Unity 6 CSharp Architecture\n\nPragmatic C# architecture for Unity 6.7.\n",
        )
        write_note(
            self.vault,
            "08 Gameplay and CSharp Architecture/Cinemachine 3 Camera Architecture.md",
            "Cinemachine 3 Camera Architecture",
            ["cinemachine", "camera", "rig", "unity6"],
            ["Use CinemachineCamera blends and Impulse for camera rigs."],
            "# Cinemachine 3 Camera Architecture\n\nCamera rig setup with CinemachineDeoccluder.\n",
        )
        write_note(
            self.vault,
            "09 Game Design and Level Design/Core Loops Systems and Risk-Reward Tuning.md",
            "Core Loops Systems and Risk-Reward Tuning",
            ["game-design", "loop", "balance", "synergy"],
            ["Build closed systemic loops instead of flat cargo-cult upgrades."],
            "# Core Loops Systems and Risk-Reward Tuning\n\nBalance spreadsheets, eDPS, eHP, and closed loops.\n",
        )
        write_note(
            self.vault,
            "06 Shaders Lighting VFX and Audio/Unity 6 URP Render Graph and Custom Shaders.md",
            "Unity 6 URP Render Graph and Custom Shaders",
            ["shader", "urp", "rendergraph", "hlsl"],
            ["Author custom URP Render Graph passes and HLSL shaders."],
            "# Unity 6 URP Render Graph and Custom Shaders\n\nShader authoring in URP.\n",
        )
        write_note(
            self.vault,
            "06 Shaders Lighting VFX and Audio/Real Recorded Audio Pipeline and Licensing.md",
            "Real Recorded Audio Pipeline and Licensing",
            ["audio", "sfx", "wav", "loudness", "mixer"],
            ["Keep lossless .wav source files and target -24 LKFS on PC/Console."],
            "# Real Recorded Audio Pipeline and Licensing\n\nAudio loudness and licensing.\n",
        )
        write_note(
            self.vault,
            "08 Gameplay and CSharp Architecture/Production Save Systems.md",
            "Production Save Systems",
            ["save", "serialization", "atomic", "cloud"],
            ["Use atomic save swaps and versioned schemas."],
            "# Production Save Systems\n\nSave serialization and recovery.\n",
        )
        write_note(
            self.vault,
            "11 Profiling Optimization and Build QA/Unity 6 Profiling and RenderDoc.md",
            "Unity 6 Profiling and RenderDoc",
            ["profiling", "performance", "fps", "memory", "gc"],
            ["Profile CPU/GPU frame time and GC allocations."],
            "# Unity 6 Profiling and RenderDoc\n\nOptimization workflow.\n",
        )
        # Simulated Pillar 12 Xkoster notes
        write_note(
            self.vault,
            "12 Indie Production Marketing and Steam Shipping/Indie Production Discipline Warmup and Finishing Games.md",
            "Indie Production Discipline Warmup and Finishing Games",
            ["production", "warmup", "scope", "finishing", "polish"],
            ["Run warmup before dev and scope to 20-30% capacity."],
            "# Indie Production Discipline Warmup and Finishing Games\n\nPoint of no return and polish budgets.\n",
        )
        write_note(
            self.vault,
            "12 Indie Production Marketing and Steam Shipping/Playtesting Critique and 18-Games Failure Taxonomy.md",
            "Playtesting Critique and 18-Games Failure Taxonomy",
            ["playtest", "critique", "roast", "onboarding", "failure"],
            ["Avoid instant first-60s deaths, soft-locks, and missing feedback."],
            "# Playtesting Critique and 18-Games Failure Taxonomy\n\nRoast findings and demo median retention.\n",
        )
        write_note(
            self.vault,
            "12 Indie Production Marketing and Steam Shipping/Steam Store Page Capsules Next Fest and Indie Marketing.md",
            "Steam Store Page Capsules Next Fest and Indie Marketing",
            ["steam", "wishlist", "capsule", "next-fest", "marketing", "demo"],
            ["Optimize 3-second capsule CTR, wishlists, and Next Fest strategy."],
            "# Steam Store Page Capsules Next Fest and Indie Marketing\n\nStore page conversion and Shorts math.\n",
        )
        write_note(
            self.vault,
            "12 Indie Production Marketing and Steam Shipping/Indie Business Publishers Self-Publishing and Pricing.md",
            "Indie Business Publishers Self-Publishing and Pricing",
            ["publisher", "pitch", "deck", "revshare", "pricing", "business"],
            ["Never sign 30% revshare for zero-funding marketing-only deals."],
            "# Indie Business Publishers Self-Publishing and Pricing\n\nPublisher pitch decks and regional pricing.\n",
        )
        write_note(
            self.vault,
            "12 Indie Production Marketing and Steam Shipping/AI Pragmatism Craft and Avoiding AI Slop in Game Dev.md",
            "AI Pragmatism Craft and Avoiding AI Slop in Game Dev",
            ["ai", "slop", "craft", "disclosure", "capsule"],
            ["Avoid raw AI capsules and unedited LLM prose on Steam."],
            "# AI Pragmatism Craft and Avoiding AI Slop in Game Dev\n\nAI slop perception and vibe coding limits.\n",
        )
        write_note(
            self.vault,
            "12 Indie Production Marketing and Steam Shipping/Xkoster Game Design Vocabulary and Mental Models.md",
            "Xkoster Game Design Vocabulary and Mental Models",
            ["xkoster", "vocabulary", "mental-models", "grok", "diegetic"],
            ["Bilingual RU/EN glossary of Xkoster game-design terms."],
            "# Xkoster Game Design Vocabulary and Mental Models\n\nGrok, pacing, telegraphing, and errata.\n",
        )
        # Russian-only fixture note to test bidirectional EN -> RU synonym hits
        write_note(
            self.vault,
            "12 Indie Production Marketing and Steam Shipping/RU Only Xkoster Notes.md",
            "RU Only Xkoster Notes",
            ["заметки", "инди"],
            ["Прогрев перед разработкой, грокать механики, прожарка демо и вишлисты."],
            "# RU Only Xkoster Notes\n\nБоёвка, каргокульт, нейрообложка и ёмкость жанра.\n",
        )
        (self.vault / "SYMPTOMS.md").write_text(
            "---\ntitle: SYMPTOMS\ntags: [symptoms]\nstatus: verified\n---\n\n"
            "# Symptoms\n\n"
            "- Need trust hierarchy overview | [[00 Start Here]]\n",
            encoding="utf-8",
        )

        # Simulated LihFolk folder and upstream repo with SKILL.md + unindexed README.md
        lf_dir = self.lihfolk / "14 3D Modeling"
        lf_dir.mkdir(parents=True, exist_ok=True)
        (lf_dir / "Forms.md").write_text(
            "---\ntags: [modeling]\n---\n\n<!-- tldr:start -->\n- Primary forms first.\n<!-- tldr:end -->\n\n# Forms\n",
            encoding="utf-8",
        )
        up_skill = self.vault / "_upstream" / "pack" / "skills" / "demo-skill"
        up_skill.mkdir(parents=True, exist_ok=True)
        (up_skill / "SKILL.md").write_text(
            "---\nname: demo-skill\ndescription: Demo skill\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        (self.vault / "_upstream" / "pack" / "README.md").write_text("# Unindexed README\n", encoding="utf-8")

        self.unity_refs.mkdir(parents=True, exist_ok=True)
        (self.unity_refs / "ref-a").mkdir(parents=True, exist_ok=True)
        (self.unity_refs / "ref-a" / "ref-a.md").write_text(
            "---\nname: ref-a\ndescription: Ref A\n---\n\n# Ref A\n",
            encoding="utf-8",
        )

    def tearDown(self):
        self.tmp.cleanup()

    def test_cyrillic_tokenization_and_yo_normalization(self):
        import vault as v

        toks = v.tokenize("геймдизайн и боёвка на костре с ёмкостью")
        self.assertIn("геймдизайн", toks)
        self.assertEqual(v.tokenize("боёвка"), v.tokenize("боевка"))
        self.assertEqual(v.tokenize("ёмкость"), v.tokenize("емкость"))
        self.assertNotIn("и", toks)
        self.assertNotIn("на", toks)
        self.assertNotIn("с", toks)

    def test_tech_tokens_and_versions_preserved(self):
        import vault as v

        toks = v.tokenize("Unity 6.7 LTS 6000.7 Blender 5.2 C# C++ .NET 2D 3D 4K 60fps UI AI GC DI")
        for expected in ("unity", "6.7", "6000.7", "5.2", "csharp", "cpp", "dotnet", "2d", "3d", "4k", "60fps", "60", "fps", "ui", "ai", "gc", "di"):
            self.assertIn(expected, toks, msg=f"missing token {expected!r} in {toks}")

    def test_safe_english_and_cyrillic_stemming(self):
        import vault as v

        same_pairs = (
            ("addressable", "addressables"),
            ("frame", "frames"),
            ("particle", "particles"),
            ("state", "states"),
            ("scene", "scenes"),
            ("probe", "probes"),
            ("curve", "curves"),
            ("style", "styles"),
            ("theme", "themes"),
            ("sprite", "sprites"),
            ("bundle", "bundles"),
            ("capsule", "capsules"),
            ("cache", "cached"),
            ("cache", "caching"),
            ("shade", "shading"),
            ("bake", "baking"),
            ("scale", "scaled"),
            ("merge", "merged"),
            ("canvas", "canvases"),
            ("atlas", "atlases"),
            ("mesh", "meshes"),
            ("pass", "passes"),
            ("box", "boxes"),
            ("fix", "fixes"),
            ("rig", "rigging"),
            ("cull", "culling"),
            ("profiling", "profiler"),
            ("profile", "profiles"),
            ("геймдизайн", "геймдизайна"),
            ("баланс", "баланса"),
            ("прототип", "прототипа"),
            ("игрок", "игроков"),
            ("вишлист", "вишлисты"),
            ("вишлист", "вишлистов"),
            ("прогрев", "прогрева"),
            ("прожарка", "прожарки"),
            ("боёвка", "боевка"),
        )
        for a, b in same_pairs:
            self.assertEqual(v.stem(a), v.stem(b), msg=f"stem({a!r})={v.stem(a)!r} != stem({b!r})={v.stem(b)!r}")

        self.assertNotEqual(v.stem("profiling"), v.stem("profiles"))
        for preserved in ("loudness", "physics", "focus", "status", "radius", "bias", "canvas", "atlas"):
            self.assertEqual(v.stem(preserved), preserved)
        for short_ru in ("игра", "луп", "код", "арт", "стим"):
            self.assertEqual(v.stem(short_ru), short_ru)
        self.assertEqual(v.stem("грокать"), "грока")

    def test_bilingual_ru_en_search_and_pillar12_routing(self):
        import vault as v

        self.assertIn("wav", v.SYNONYMS["sound"])
        self.assertNotIn("ogg", v.SYNONYMS["sound"])

        idx = v.build_search_index(self.vault, self.unity_refs, self.lihfolk, include_lihfolk=True)
        cases = (
            ("геймдизайн баланс каргокульт", "Core Loops Systems and Risk-Reward Tuning"),
            ("стим капсула вишлисты", "Steam Store Page Capsules Next Fest and Indie Marketing"),
            ("прогрев скоуп", "Indie Production Discipline Warmup and Finishing Games"),
            ("грокать костер", "Xkoster Game Design Vocabulary and Mental Models"),
            ("прожарка плейтест", "Playtesting Critique and 18-Games Failure Taxonomy"),
            ("издатель питч", "Indie Business Publishers Self-Publishing and Pricing"),
            ("ии слоп вайбкодинг", "AI Pragmatism Craft and Avoiding AI Slop in Game Dev"),
            ("шейдер", "Unity 6 URP Render Graph and Custom Shaders"),
            ("сохранение", "Production Save Systems"),
            ("звук", "Real Recorded Audio Pipeline and Licensing"),
            ("оптимизация", "Unity 6 Profiling and RenderDoc"),
            ("камера риг", "Cinemachine 3 Camera Architecture"),
            ("Unity 6.7 C# Awaitable", "Unity 6 CSharp Architecture"),
            ("steam capsule wishlist", "Steam Store Page Capsules Next Fest and Indie Marketing"),
            ("publisher pitch revshare", "Indie Business Publishers Self-Publishing and Pricing"),
            ("ai slop disclosure", "AI Pragmatism Craft and Avoiding AI Slop in Game Dev"),
            ("roast playtest failure", "Playtesting Critique and 18-Games Failure Taxonomy"),
            ("warmup scope finishing", "Indie Production Discipline Warmup and Finishing Games"),
            ("grok xkoster vocabulary", "Xkoster Game Design Vocabulary and Mental Models"),
        )
        for q, expected in cases:
            hits = v.search(idx, q, k=3)
            self.assertGreaterEqual(len(hits), 1, msg=f"no hits for {q!r}")
            self.assertEqual(hits[0]["title"], expected, msg=f"query={q!r} got {hits[0]['title']!r}")

        # Bidirectional EN -> RU hit on Russian-only note
        ru_only_cases = ("warmup", "grok", "roast", "wishlist")
        for q in ru_only_cases:
            hits = v.search(idx, q, k=5)
            self.assertTrue(
                any(h["title"] == "RU Only Xkoster Notes" for h in hits),
                msg=f"EN query {q!r} failed to match Russian-only note via EN->RU synonyms: {[h['title'] for h in hits]}",
            )

    def test_find_doc_and_read_by_filename_stem(self):
        import vault as v

        (self.vault / "SYMPTOMS.md").write_text(
            "---\ntitle: SYMPTOMS\ntags: [symptoms]\nstatus: verified\n---\n\n"
            "# Symptoms\n\n"
            "- Need trust hierarchy overview | [[00 Start Here]]\n"
            "- Need trust hierarchy by title | [[Start Here]]\n"
            "- Need trust hierarchy overview | [[Start Here]]\n",
            encoding="utf-8",
        )
        idx = v.build_search_index(self.vault, None, None, include_lihfolk=False)
        doc = v._find_doc(idx, "00 Start Here")
        self.assertIsNotNone(doc)
        self.assertEqual(doc["stem"], "00 Start Here")
        self.assertEqual(len(doc["sym"]), 2)
        self.assertEqual(v.list_sections(idx, "00 Start Here"), ["Trust Hierarchy"])
        text = v.read_section(idx, "00 Start Here", "Trust")
        self.assertIn("Native notes first.", text)

    def test_index_slim_emits_valid_piped_link_and_validator_checks_it(self):
        import build_index as bi

        content = bi.generate_index_slim(self.vault)
        self.assertIn("[[00 Start Here|Start Here]]", content)
        self.assertNotIn("[[Start Here]]", content)
        self.assertEqual(bi.validate_vault(self.vault), [])

        index_path = self.vault / "INDEX_SLIM.md"
        index_path.write_text(content + "\n- [[Start Here]]\n", encoding="utf-8")
        issues = bi.validate_vault(self.vault)
        self.assertTrue(any("broken-wikilink" in i and "INDEX_SLIM.md" in i for i in issues), msg=str(issues))

        index_path.write_text(content + "\n- Dash \u2014 here\n", encoding="utf-8")
        issues = bi.validate_vault(self.vault)
        self.assertTrue(any("unicode-dash" in i and "INDEX_SLIM.md" in i for i in issues), msg=str(issues))

    def test_cache_signature_tracks_lihfolk_and_keys_by_config(self):
        import time
        from unittest import mock
        import vault as v

        sig1 = v._cache_signature(self.vault, self.unity_refs, self.lihfolk, True)
        # Unindexed README.md under _upstream must not alter cache signature.
        time.sleep(0.01)
        readme = self.vault / "_upstream" / "pack" / "README.md"
        readme.write_text("# Modified unindexed README content!\n", encoding="utf-8")
        sig_readme = v._cache_signature(self.vault, self.unity_refs, self.lihfolk, True)
        self.assertEqual(sig1, sig_readme)

        # Indexed SKILL.md under _upstream must alter cache signature.
        time.sleep(0.01)
        skill = self.vault / "_upstream" / "pack" / "skills" / "demo-skill" / "SKILL.md"
        skill.write_text("---\nname: demo-skill\ndescription: Updated demo skill\n---\n\n# Demo\n", encoding="utf-8")
        sig_skill = v._cache_signature(self.vault, self.unity_refs, self.lihfolk, True)
        self.assertNotEqual(sig1, sig_skill)

        # Editing a LihFolk note must alter cache signature when include_lihfolk=True.
        time.sleep(0.01)
        lf_note = self.lihfolk / "14 3D Modeling" / "Forms.md"
        lf_note.write_text(lf_note.read_text(encoding="utf-8") + "\nUpdated line.\n", encoding="utf-8")
        sig_lf = v._cache_signature(self.vault, self.unity_refs, self.lihfolk, True)
        self.assertNotEqual(sig_skill, sig_lf)

        # Config-keyed cache files avoid thrashing across flags and write atomically.
        with mock.patch.object(v, "DEFAULT_VAULT_ROOT", self.vault):
            v.load_or_build_index(self.vault, self.unity_refs, self.lihfolk, True, use_cache=True)
            v.load_or_build_index(self.vault, self.unity_refs, self.lihfolk, False, use_cache=True)
            v.load_or_build_index(self.vault, None, self.lihfolk, False, use_cache=True)
            cache_dir = self.vault / "_tools" / ".cache"
            cache_files = sorted(p.name for p in cache_dir.iterdir())
            self.assertEqual(len(cache_files), 3, msg=f"expected 3 distinct cache files, got {cache_files}")
            for name in cache_files:
                self.assertRegex(name, r"^search_[0-9a-f]{8}\.json$")
            self.assertFalse(any(".tmp." in name for name in cache_files))

    def test_validator_scans_tools_py_skills_agents_rules_and_counts(self):
        import build_index as bi

        tools_dir = self.vault / "_tools"
        tools_dir.mkdir(parents=True, exist_ok=True)
        (tools_dir / "sample.py").write_text("# bad \u2014 dash\n", encoding="utf-8")
        cache_dir = tools_dir / ".cache"
        cache_dir.mkdir(parents=True, exist_ok=True)
        (cache_dir / "ignored.py").write_text("# ignored \u2014 dash\n", encoding="utf-8")
        pycache_dir = tools_dir / "__pycache__"
        pycache_dir.mkdir(parents=True, exist_ok=True)
        (pycache_dir / "ignored.py").write_text("# ignored \u2014 dash\n", encoding="utf-8")

        (self.vault / "skills" / "demo-skill").mkdir(parents=True, exist_ok=True)
        (self.vault / "skills" / "demo-skill" / "SKILL.md").write_text(
            "---\nname: demo-skill\ndescription: demo\n---\n\nSee [[Missing Skill Target]] and `[[Ignored Code]]`.\n",
            encoding="utf-8",
        )
        (self.vault / "agents").mkdir(parents=True, exist_ok=True)
        (self.vault / "agents" / "demo.md").write_text("See [[Missing Agent Target]].\n", encoding="utf-8")
        (self.vault / "rules").mkdir(parents=True, exist_ok=True)
        (self.vault / "rules" / "AGENTS.md").write_text("See [[Missing Rule Target]].\n", encoding="utf-8")

        # Stale counts in root hub docs
        (self.vault / "000 Home.md").write_text(
            "---\ntitle: 000 Home\ntags: [home]\nstatus: verified\n---\n\n(99 Guides across 99 Pillars)\n99 searchable native notes\n",
            encoding="utf-8",
        )
        (self.vault / "plugin.json").write_text(
            json.dumps({"name": "demo", "description": "99 curated guides across 99 pillars; 99 searchable native notes"}),
            encoding="utf-8",
        )
        (self.vault / "README.md").write_text(
            "# Demo\n\n99 guides across 99 pillars and 99 focused skills.\n",
            encoding="utf-8",
        )

        issues = bi.validate_vault(self.vault)
        self.assertTrue(any("unicode-dash" in i and "_tools/sample.py" in i for i in issues), msg=str(issues))
        self.assertFalse(any(".cache" in i or "__pycache__" in i for i in issues), msg=str(issues))
        self.assertTrue(any("broken-wikilink" in i and "Missing Skill Target" in i for i in issues), msg=str(issues))
        self.assertFalse(any("Ignored Code" in i for i in issues), msg=str(issues))
        self.assertTrue(any("broken-wikilink" in i and "Missing Agent Target" in i for i in issues), msg=str(issues))
        self.assertTrue(any("broken-wikilink" in i and "Missing Rule Target" in i for i in issues), msg=str(issues))
        self.assertTrue(any("count-mismatch" in i and "000 Home.md" in i for i in issues), msg=str(issues))
        self.assertTrue(any("count-mismatch" in i and "plugin.json" in i for i in issues), msg=str(issues))
        self.assertTrue(any("count-mismatch" in i and "README.md" in i for i in issues), msg=str(issues))

    def test_live_vault_portability_and_new_pillar_guides(self):
        import vault as v

        # No personal absolute home directory leaked into authored public repo files.
        import re

        home_re = re.compile(r"/home/[A-Za-z0-9._-]+/")
        leaked = []
        for dirpath, dirnames, filenames in os.walk(VAULT_ROOT):
            dirnames[:] = sorted(
                d for d in dirnames
                if d not in {"_upstream", ".git", ".cache", "__pycache__", ".obsidian"}
            )
            for fname in sorted(filenames):
                if not fname.endswith((".md", ".py", ".json")):
                    continue
                p = Path(dirpath) / fname
                rel = str(p.relative_to(VAULT_ROOT))
                if home_re.search(p.read_text(encoding="utf-8", errors="ignore")):
                    leaked.append(rel)
        self.assertEqual(leaked, [], msg=f"hardcoded home path in: {leaked}")

        idx = v.build_search_index(
            vault_root=VAULT_ROOT,
            unity_refs_root=None,
            lihfolk_root=None,
            include_lihfolk=False,
        )
        checks = {
            "spriteatlas v2 ruletile pixel perfect 2d physics": "Unity 6 2D Pipeline Sprites Tilemaps and Physics",
            "ngo vs unity netcode ghosts authority mppm": "Unity 6 Multiplayer Netcode Authority and Replication",
            "localization selectedlocale smart strings cjk fallback": "Unity 6 Localization TextMeshPro Fonts and RTL Pipelines",
            "steampipe depot vdf auto-cloud steam deck verified": "Steamworks SDK Integration Builds Depots and Cloud Saves",
            "blender scene harmonization floating clipping stairs pipes": "Blender Scene Assembly Style Harmonization and Spatial QA",
            "мешанина стилей блендер левитируют пересечения лестница трубы неон": "Blender Scene Assembly Style Harmonization and Spatial QA",
        }
        for query, expected_title in checks.items():
            hits = v.search(idx, query, k=3)
            self.assertGreaterEqual(len(hits), 1, msg=f"no hits for {query}")
            self.assertEqual(hits[0]["title"], expected_title, msg=f"{query} -> {hits[0]['title']}")

        # Pure-router rules/AGENTS.md + modular playbooks/ checks.
        rules_text = (VAULT_ROOT / "rules" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertLess(len(rules_text), 2600, msg=f"rules/AGENTS.md too large: {len(rules_text)} chars")
        expected_playbooks = [
            "01-kickoff-and-memory.md",
            "02-blender-modeling-and-scenes.md",
            "03-art-direction-and-styles.md",
            "04-ui-and-ux.md",
            "05-gameplay-and-architecture.md",
            "06-qa-profiling-and-shipping.md",
        ]
        playbooks_dir = VAULT_ROOT / "playbooks"
        for fname in expected_playbooks:
            self.assertIn(f"playbooks/{fname}", rules_text)
            self.assertTrue((playbooks_dir / fname).is_file(), msg=f"missing playbook {fname}")
        self.assertFalse(any("playbooks/" in d["rel"] for d in idx["docs"]), msg="playbooks must not be indexed as native notes")
        self.assertFalse(any("benchmarks/" in d["rel"] for d in idx["docs"]), msg="benchmarks must not be indexed as native notes")

        # Live nested H3 section reading regressions.
        static_preset = v.read_section(idx, "FBX vs GLB Export Settings for Unity 6", "Static Mesh Preset")
        self.assertIn("Static Mesh Preset", static_preset)
        self.assertNotIn("Rigged Character Preset", static_preset)
        self.assertNotIn("not found", static_preset.lower())

        roast = v.read_section(idx, "Asset Quality Rubric and Blind Critique", "Publisher Roast")
        self.assertIn("Publisher Roast", roast)
        self.assertNotIn("Anti-Toxic-Positivity", roast)
        self.assertNotIn("not found", roast.lower())

    def test_read_nested_h3_and_h4_sections_and_parent_h2_includes_children(self):
        import vault as v

        write_note(
            self.vault,
            "04 Blender/Nested Sections Demo.md",
            "Nested Sections Demo",
            ["blender", "sections"],
            ["Nested heading demo."],
            (
                "# Nested Sections Demo\n\n"
                "## Parent H2\nIntro line.\n\n"
                "### Child H3\nChild line.\n\n"
                "#### Grandchild H4\nGrandchild line.\n\n"
                "#### Sibling H4\nSibling h4 line.\n\n"
                "### Sibling H3\nSibling h3 line.\n\n"
                "## Next H2\nNext h2 line.\n"
            ),
        )
        idx = v.build_search_index(self.vault, None, None, include_lihfolk=False)
        sections = v.list_sections(idx, "Nested Sections Demo")
        self.assertIn("Parent H2", sections)
        self.assertIn("Child H3", sections)
        self.assertIn("Grandchild H4", sections)

        parent = v.read_section(idx, "Nested Sections Demo", "Parent H2")
        self.assertIn("Intro line.", parent)
        self.assertIn("Child line.", parent)
        self.assertIn("Grandchild line.", parent)
        self.assertIn("Sibling h3 line.", parent)
        self.assertNotIn("Next h2 line.", parent)

        child = v.read_section(idx, "Nested Sections Demo", "Child H3")
        self.assertIn("Child line.", child)
        self.assertIn("Grandchild line.", child)
        self.assertIn("Sibling h4 line.", child)
        self.assertNotIn("Sibling h3 line.", child)
        self.assertNotIn("Next h2 line.", child)

        grand = v.read_section(idx, "Nested Sections Demo", "Grandchild H4")
        self.assertIn("Grandchild line.", grand)
        self.assertNotIn("Sibling h4 line.", grand)
        self.assertNotIn("Sibling h3 line.", grand)

    def test_headings_inside_fenced_code_blocks_are_ignored(self):
        import vault as v

        write_note(
            self.vault,
            "04 Blender/Fenced Headings Demo.md",
            "Fenced Headings Demo",
            ["blender", "code"],
            ["Fenced code blocks should not split headings."],
            (
                "# Fenced Headings Demo\n\n"
                "## Real Section\n"
                "```bash\n"
                "# bash comment\n"
                "## fake bash heading\n"
                "echo ok\n"
                "```\n"
                "After bash fence.\n"
                "~~~markdown\n"
                "## fake tilde heading\n"
                "~~~\n"
                "After tilde fence.\n\n"
                "## Second Section\n"
                "End line.\n"
            ),
        )
        idx = v.build_search_index(self.vault, None, None, include_lihfolk=False)
        doc = v._find_doc(idx, "Fenced Headings Demo")
        self.assertIsNotNone(doc)
        self.assertNotIn("fake bash heading", doc["heads"])
        self.assertNotIn("fake tilde heading", doc["heads"])
        self.assertNotIn("bash comment", doc["heads"])

        secs = v.list_sections(idx, "Fenced Headings Demo")
        self.assertEqual(secs, ["Real Section", "Second Section"])

        real = v.read_section(idx, "Fenced Headings Demo", "Real Section")
        self.assertIn("After bash fence.", real)
        self.assertIn("After tilde fence.", real)
        self.assertNotIn("End line.", real)

    def test_read_nested_unity_official_reference_section(self):
        import vault as v

        skill_dir = self.unity_refs / "sample-unity-skill"
        refs_dir = skill_dir / "references"
        refs_dir.mkdir(parents=True, exist_ok=True)
        (skill_dir / "sample-unity-skill.md").write_text(
            "---\nname: sample-unity-skill\ndescription: Sample official skill\n---\n\n"
            "# Sample Unity Skill\n\n## Overview\nTop overview.\n",
            encoding="utf-8",
        )
        (refs_dir / "subtopic.md").write_text(
            "# Subtopic\n\n## Nested Guide\nNested ref body text.\n\n## Other Ref\nOther body.\n",
            encoding="utf-8",
        )
        idx = v.build_search_index(self.vault, self.unity_refs, None, include_lihfolk=False)
        secs = v.list_sections(idx, "sample-unity-skill")
        self.assertIn("Overview", secs)
        self.assertIn("Nested Guide", secs)

        nested = v.read_section(idx, "sample-unity-skill", "Nested Guide")
        self.assertIn("Nested ref body text.", nested)
        self.assertNotIn("Other body.", nested)

    def test_colloquial_ru_en_queries_live_vault(self):
        import vault as v

        cases = (
            ("как сделать так чтобы моделька не была розовой в юнити", 2, (
                "Unity 6 URP PBR Channel Packing and Mask Maps",
                "Unity 6 URP Render Graph and Custom Shaders",
            )),
            ("персонаж проваливается под пол или дергается при ходьбе", 1, (
                "Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps",
            )),
            ("картинка мыльная и блестит как пластик", 2, (
                "Unity 6 URP PBR Channel Packing and Mask Maps",
                "Texel Density Trim Sheets and Modular Kits",
            )),
            ("как быстро проверить почему игра тормозит и фризит", 2, (
                "Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage",
                "Unity 6 Memory Management GC Elimination and Addressables Budgets",
            )),
            ("как не сгореть и доделать инди игру до релиза в стиме", 2, (
                "Indie Production Discipline Warmup and Finishing Games",
            )),
            ("как сделать страшный коридор без скримеров", 1, (
                "Psychological Horror and Tension Design",
            )),
            ("лестница и двери выглядят лениво и криво", 1, (
                "Blender Scene Assembly Style Harmonization and Spatial QA",
            )),
            ("почему травы мало и за горами пусто", 1, (
                "Blender Scene Assembly Style Harmonization and Spatial QA",
            )),
            ("мой юай желтый и с уродливыми обводками", 2, (
                "Color Psychology and Palette Design",
                "UI Game Feel and Interaction Feedback",
            )),
            ("why does my character import sideways and huge from blender", 1, (
                "Blender Scene Setup Scale Axis and Pivots",
            )),
            ("my game looks plastic and oversaturated with ugly yellow ui", 2, (
                "Color Psychology and Palette Design",
                "UI Game Feel and Interaction Feedback",
            )),
            ("how do i stop gc spikes and stutters in unity 6", 1, (
                "Unity 6 Memory Management GC Elimination and Addressables Budgets",
            )),
            ("steam page gets impressions but nobody wishlists", 1, (
                "Steam Store Page Capsules Next Fest and Indie Marketing",
            )),
            ("grass looks sparse and horizon looks empty behind hills", 1, (
                "Blender Scene Assembly Style Harmonization and Spatial QA",
            )),
            ("doors and stairs look lazy and floaty in blender", 1, (
                "Blender Scene Assembly Style Harmonization and Spatial QA",
            )),
            ("how to make a cozy low poly scene without looking unfinished", 2, (
                "Blender Scene Assembly Style Harmonization and Spatial QA",
                "From Blockout to Production-Ready Assets",
            )),
            ("character falls through floor and jitters when walking", 1, (
                "Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps",
            )),
            ("model turned pink in unity urp", 2, (
                "Unity 6 URP PBR Channel Packing and Mask Maps",
                "Unity 6 URP Render Graph and Custom Shaders",
            )),
            ("game lags and drops frames when particles spawn", 1, (
                "VFX Particle Budgets and Diegetic Effects",
            )),
        )
        modes = [("native-only", v.build_search_index(VAULT_ROOT, None, None, include_lihfolk=False))]
        if v.DEFAULT_LIHFOLK_ROOT.is_dir():
            modes.append((
                "full-local",
                v.build_search_index(VAULT_ROOT, v.DEFAULT_UNITY_REFS, v.DEFAULT_LIHFOLK_ROOT, include_lihfolk=True),
            ))
        for mode_name, idx in modes:
            for query, top_n, accepted in cases:
                with self.subTest(mode=mode_name, query=query):
                    hits = v.search(idx, query, k=top_n)
                    titles = [h["title"] for h in hits]
                    self.assertTrue(
                        any(t in accepted for t in titles),
                        msg=f"[{mode_name}] {query!r} -> {titles} (expected one of {accepted})",
                    )

    def test_mit_license_and_manifest_parity(self):
        import build_index as bi

        lic_path = VAULT_ROOT / "LICENSE"
        self.assertTrue(lic_path.is_file(), msg="Missing LICENSE at repo root")
        lic_text = lic_path.read_text(encoding="utf-8")
        self.assertIn("MIT License", lic_text)
        self.assertIn("Permission is hereby granted, free of charge", lic_text)

        notices_path = VAULT_ROOT / "THIRD_PARTY_NOTICES.md"
        self.assertTrue(notices_path.is_file(), msg="Missing THIRD_PARTY_NOTICES.md")

        root_manifest = json.loads((VAULT_ROOT / "plugin.json").read_text(encoding="utf-8"))
        codex_manifest_path = VAULT_ROOT / ".codex-plugin" / "plugin.json"
        self.assertTrue(codex_manifest_path.is_file(), msg="Missing .codex-plugin/plugin.json")
        codex_manifest = json.loads(codex_manifest_path.read_text(encoding="utf-8"))

        self.assertEqual(root_manifest.get("license"), "MIT")
        self.assertEqual(codex_manifest.get("license"), "MIT")
        self.assertEqual(codex_manifest.get("version"), root_manifest.get("version"))
        self.assertEqual(codex_manifest.get("skills"), "./skills/")

        issues = bi.validate_vault(VAULT_ROOT)
        self.assertEqual(issues, [], msg=str(issues))

    def test_codex_installer_is_portable_and_leak_free(self):
        import re

        installer = TOOLS_DIR / "install_codex.py"
        self.assertTrue(installer.is_file(), msg="Missing _tools/install_codex.py")

        codex_home = self.root / "codex_home"
        mp_json = codex_home / "local-marketplace" / ".agents" / "plugins" / "marketplace.json"
        mp_json.parent.mkdir(parents=True, exist_ok=True)
        mp_json.write_text(
            json.dumps({
                "name": "local-vaults",
                "interface": {"displayName": "Local Vaults"},
                "plugins": [{
                    "name": "other-plugin",
                    "source": {"source": "local", "path": "./plugins/other-plugin"},
                    "policy": {"installation": "AVAILABLE", "authentication": "ON_USE"},
                    "category": "Developer Tools",
                }],
            }, indent=2),
            encoding="utf-8",
        )
        old_cache = codex_home / "plugins" / "cache" / "local-vaults" / "unity-art-vault" / "2.2.0"
        old_cache.mkdir(parents=True, exist_ok=True)
        (old_cache / "stale.txt").write_text("stale", encoding="utf-8")

        subprocess.run(
            [
                sys.executable,
                str(installer),
                "--vault-root",
                str(VAULT_ROOT),
                "--codex-home",
                str(codex_home),
                "--sync-cache",
                "--verify",
            ],
            check=True,
            capture_output=True,
            text=True,
        )

        installed = codex_home / "local-marketplace" / "plugins" / "unity-art-vault"
        self.assertTrue((installed / ".codex-plugin" / "plugin.json").is_file())
        installed_skills = sorted(p.parent.name for p in (installed / "skills").glob("*/SKILL.md"))
        source_skills = sorted(p.parent.name for p in (VAULT_ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(installed_skills, source_skills)

        mp_after = json.loads(mp_json.read_text(encoding="utf-8"))
        plugin_names = [p["name"] for p in mp_after["plugins"]]
        self.assertIn("other-plugin", plugin_names)
        self.assertIn("unity-art-vault", plugin_names)

        self.assertFalse(old_cache.exists(), msg="Old cached version should be pruned on --sync-cache")
        root_ver = json.loads((VAULT_ROOT / "plugin.json").read_text(encoding="utf-8"))["version"]
        new_cache = codex_home / "plugins" / "cache" / "local-vaults" / "unity-art-vault" / root_ver
        self.assertTrue((new_cache / ".codex-plugin" / "plugin.json").is_file())

        home_re = re.compile(r"/home/[A-Za-z0-9._-]+/")
        for base in (installed, new_cache):
            for p in base.rglob("*"):
                if p.is_file() and p.suffix in (".md", ".json"):
                    self.assertIsNone(
                        home_re.search(p.read_text(encoding="utf-8")),
                        msg=f"Absolute home path leaked into {p}",
                    )

    def test_lighting_and_set_dressing_routing_and_no_benchmark_regression(self):
        import vault as v

        idx = v.build_search_index(VAULT_ROOT, None, None, include_lihfolk=False)
        cases = (
            ("set dressing cluttering 70/30 relational layout", "Environment Set Dressing Cluttering and Relational Scene Layout"),
            ("сетдрессинг наполнение пропсы кластер хлам расстановка", "Environment Set Dressing Cluttering and Relational Scene Layout"),
            ("empty center floor confetti scatter cloned crates", "Environment Set Dressing Cluttering and Relational Scene Layout"),
            ("key-to-fill ratios AgX false color dark doorway depth", "URP Atmospheric Lighting Post-Processing and Readability"),
            ("контраст экспозиция чёрный дверной проём альбедо", "URP Atmospheric Lighting Post-Processing and Readability"),
            ("36 бенчмарков Blender", "Blender Scene Benchmarks and Visual Decisions"),
            ("VHS workshop window overpowers CRT", "Blender Scene Benchmarks and Visual Decisions"),
        )
        for query, expected in cases:
            with self.subTest(query=query):
                hits = v.search(idx, query, k=2)
                self.assertGreaterEqual(len(hits), 1, msg=f"No hits for {query!r}")
                self.assertEqual(hits[0]["title"], expected, msg=f"{query!r} -> {[h['title'] for h in hits]}")

        self.assertIn("Key-to-Fill", v.read_section(idx, "URP Atmospheric Lighting Post-Processing and Readability", "Key-to-Fill"))
        self.assertIn("5-part Activity Zone", v.read_section(idx, "Environment Set Dressing Cluttering and Relational Scene Layout", "Activity Zone"))


if __name__ == "__main__":
    unittest.main()

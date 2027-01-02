"""Explore one small deterministic choice model. No packages, network, or writes."""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import sys


class ModelError(ValueError):
    pass


def read_model(path):
    with path.open("rb") as stream:
        raw = stream.read(1024 * 1024 + 1)
    if len(raw) > 1024 * 1024:
        raise ModelError("Model exceeds the 1 MiB limit; split the gameplay beat.")
    def unique(pairs):
        values = {}
        for key, value in pairs:
            if key in values:
                raise ModelError(f"Duplicate key: {key}")
            values[key] = value
        return values
    return json.loads(raw, object_pairs_hook=unique)


def validate(model):
    def phrase(x):
        return isinstance(x, str) and bool(x.strip())
    if not isinstance(model, dict):
        raise ModelError("Expected a JSON object.")
    root, nodes = model.get("start"), model.get("scenes")
    if not isinstance(nodes, dict) or not nodes or not phrase(root) or root not in nodes:
        raise ModelError("Expected named scenes and a start scene.")
    for name, node in nodes.items():
        if not phrase(name) or not isinstance(node, dict) or not phrase(node.get("read")):
            raise ModelError(f"{name}: give the player an observable situation in read.")
        if node.keys() - {"read", "moves", "end"}:
            raise ModelError(f"{name}: only read, moves and end are supported.")
        moves = node.get("moves", {})
        if not isinstance(moves, dict) or ("end" in node and (not phrase(node["end"]) or moves)):
            raise ModelError(f"{name}: invalid moves or ending.")
        for action, pair in moves.items():
            if not phrase(action) or not isinstance(pair, list) or len(pair) != 2 or not all(phrase(v) for v in pair):
                raise ModelError(f"{name}/{action}: expected [visible label, target scene].")
            if pair[1] not in nodes:
                raise ModelError(f"{name}/{action}: unknown scene {pair[1]}.")
    if not any(n.get("end") for n in nodes.values()):
        raise ModelError("Declare at least one valid stopping result. Do not model endless toys as win conditions.")
    return root, nodes


def survey(model):
    start, nodes = validate(model)
    paths, queue = {start: None}, deque([start])
    def path(state):
        trace = []
        while paths[state] is not None:
            state, action = paths[state]
            trace.append(action)
        return trace[::-1]
    incoming, results, aliases = defaultdict(set), {}, []
    edges = 0
    while queue:
        at = queue.popleft()
        node = nodes[at]
        if "end" in node:
            results.setdefault(node["end"], path(at))
        grouped = defaultdict(list)
        for action, (_, target) in node.get("moves", {}).items():
            edges += 1
            incoming[target].add(at)
            grouped[target].append(action)
            if target not in paths:
                paths[target] = (at, action)
                queue.append(target)
        for target, actions in grouped.items():
            if len(actions) > 1:
                aliases.append({"at": at, "actions": actions, "same_next_scene": target})
    can_finish = {s for s in paths if "end" in nodes[s]}
    queue = deque(can_finish)
    while queue:
        at = queue.popleft()
        for previous in incoming[at] - can_finish:
            can_finish.add(previous)
            queue.append(previous)
    trapped = [s for s in paths if s not in can_finish]
    # When even start cannot finish, the empty trace is correct; do not treat it as no witness.
    witness = None if not trapped else {"scene": trapped[0], "inputs": path(trapped[0])}
    return {
        "reachable_scenes": len(paths), "transitions": edges,
        "unreachable_scenes": sorted(nodes.keys() - paths.keys()),
        "ending_traces": results,
        "missing_endings": sorted({n["end"] for n in nodes.values() if "end" in n} - results.keys()),
        "trapped_scenes": trapped, "first_trap": witness, "same_successor": aliases,
    }


def compare(model, left, right, cap=20000):
    """Distinguish future input availability/end labels; do not score player feelings."""
    _, nodes = validate(model)
    if left not in nodes or right not in nodes:
        raise ModelError("Comparison needs two existing scene IDs.")
    first = (left, right)
    queue = deque([first])
    paths = {first: None}
    while queue:
        pair = queue.popleft()
        a, b = [nodes[x] for x in pair]
        am, bm = a.get("moves", {}), b.get("moves", {})
        if a.get("end") != b.get("end") or am.keys() != bm.keys():
            trace = []
            at = pair
            while paths[at] is not None:
                at, action = paths[at]
                trace.append(action)
            return {"distinguishable": True, "shared_inputs": trace[::-1],
                    "left": {"scene": pair[0], "actions": sorted(am), "end": a.get("end")},
                    "right": {"scene": pair[1], "actions": sorted(bm), "end": b.get("end")}}
        for action in am:
            target = am[action][1], bm[action][1]
            if target not in paths:
                if len(paths) >= cap:
                    raise ModelError("Pair exploration cap reached; no equivalence claim. Split the beat.")
                paths[target] = pair, action
                queue.append(target)
    return {"distinguishable": False, "pairs_examined": len(paths),
            "scope": "identical future input keys and declared ending labels, ignoring text, timing and feel"}


def play(model, commands=None):
    state, nodes = validate(model)
    commands = None if commands is None else iter(commands)
    while True:
        node = nodes[state]
        print(node["read"])
        if "end" in node:
            print("Result:", node["end"])
            if commands is not None and next(commands, None) is not None:
                raise ModelError("Replay contains extra inputs after the ending.")
            return
        moves = node.get("moves", {})
        if not moves:
            raise ModelError(f"Stalled at non-terminal scene: {state}.")
        for key, (label, _) in moves.items():
            print(f"  {key}: {label}")
        if commands is None:
            try:
                key = input("> ").strip()
            except EOFError:
                return
            if key not in moves:
                print("Choose a listed action.")
                continue
        else:
            key = next(commands, None)
            if key is None:
                return
            if key not in moves:
                raise ModelError(f"{state}: action {key!r} is not available.")
        state = moves[key][1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", nargs="?", type=Path, default=Path(__file__).with_name("last_ferry.json"))
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--play", action="store_true", help="Play the text greybox; EOF to stop.")
    group.add_argument("--replay", nargs="*", metavar="ACTION", help="Follow exact player input keys.")
    group.add_argument("--compare", nargs=2, metavar=("LEFT_SCENE", "RIGHT_SCENE"), help="Shortest common input sequence revealing a mechanical difference.")
    args = parser.parse_args()
    try:
        model = read_model(args.model)
        if args.compare:
            print(json.dumps(compare(model, *args.compare), indent=2, ensure_ascii=False))
            return 0
        if args.play or args.replay is not None:
            play(model, None if args.play else args.replay)
            return 0
        result = survey(model)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1 if result["trapped_scenes"] or result["missing_endings"] else 0
    except (ValueError, OSError, RecursionError) as error:
        print(f"Invalid model or replay: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

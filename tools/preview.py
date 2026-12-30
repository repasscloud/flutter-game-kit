"""Preview feature resolution without installing Dart or writing a project."""
import argparse
import json
from pathlib import Path

spec = json.loads(Path(__file__).with_name("features.json").read_text())
known = set().union(*spec["groups"].values())


def resolve(preset, include=(), exclude=()):
    blocked = set(exclude)
    selected = (set(spec["presets"][preset]) - blocked) | set(include)
    unknown = (selected | blocked) - known
    if unknown:
        raise ValueError("Unknown features " + ", ".join(sorted(unknown)))
    result = set()

    def visit(key, path):
        chain = " -> ".join(path + [key])
        if key in blocked or key in path or key not in known:
            raise ValueError("Invalid dependency " + chain)
        if key in result:
            return
        for dep in spec["requires"].get(key, []):
            visit(dep, path + [key])
        result.add(key)

    for key in sorted(selected):
        visit(key, [])
    return dict(requested=sorted(selected), excluded=sorted(blocked),
                inferred=sorted(result - selected), resolved=sorted(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preset", choices=spec["presets"], default="minimal")
    parser.add_argument("--with", dest="include", default="")
    parser.add_argument("--without", dest="exclude", default="")
    args = parser.parse_args()
    try:
        print(json.dumps(resolve(args.preset, filter(None, args.include.split(",")),
                                 filter(None, args.exclude.split(","))), indent=2))
    except ValueError as error:
        parser.error(str(error))

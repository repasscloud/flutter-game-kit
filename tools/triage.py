#!/usr/bin/env python3
"""Reconcile FGK planning metadata. Dry run unless --apply is supplied."""
import json
import subprocess
import sys
from pathlib import Path

repo = "repasscloud/flutter-game-kit"
plan = json.loads(Path(__file__).with_name("backlog.json").read_text())
apply = sys.argv[1:] == ["--apply"]


def api(path, data=None, method="POST"):
    cmd = ["gh", "api", f"repos/{repo}/{path}"]
    if data is None:
        cmd += ["--paginate", "--slurp"]
        return sum(json.loads(subprocess.check_output(cmd)), [])
    print(method, path, data, flush=True)
    if apply:
        return json.loads(subprocess.check_output(
            cmd + ["-X", method, "--input", "-"], input=json.dumps(data).encode()))
    return {"number": -1}


issues = {i["number"]: i for i in api("issues?state=all&per_page=100")}
labels = {l["name"] for l in api("labels?per_page=100")}
milestones = {m["title"]: m["number"] for m in api("milestones?state=all&per_page=100")}
for row in plan["issues"]:
    if not issues[row["number"]]["title"].startswith("[" + row["id"] + "]"):
        sys.exit("Unexpected issue identity, stopping")
for name, color, description in plan["labels"]:
    if name not in labels:
        api("labels", dict(name=name, color=color, description=description))
for m in plan["milestones"]:
    if m["title"] not in milestones:
        milestones[m["title"]] = api("milestones", m)["number"]
for row in plan["issues"]:
    num = row["number"]
    issue = issues[num]
    target = milestones[plan["milestones"][row["milestone"]]["title"]]
    path = f"issues/{num}"
    if not issue["milestone"]:
        api(path, {"milestone": target}, "PATCH")
    missing = sorted(set(row["labels"]) - {l["name"] for l in issue["labels"]})
    if missing:
        api(path + "/labels", {"labels": missing})

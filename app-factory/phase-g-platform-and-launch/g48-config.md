---
title: "g48-config"
updated: "2026-12-28"
doc-id: "mb-ce4dc66c"
type: step
tags: ["PDLF", "hosting", "security"]
aliases: ["mb-ce4dc66c"]
---
# Step 48 — Release Image Definition: Configuration

The fixed values of Step 48, and every file of `{slug}-deploy`. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-g-platform-and-launch/g48-reference|Step 48 Reference]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-reference.md). What the step is and why: [[[pdlf:app-factory/phase-g-platform-and-launch/g48-explainer|Step 48 Explainer]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-explainer.md). What it must prove: [[[pdlf:app-factory/phase-g-platform-and-launch/g48-test-spec|Step 48 Test Specification]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-test-spec.md).

`{run}` and `{app2_package}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, sets them. The run is `app3`. `{slug}` is the product; `{tag}` is the release's tag of `{slug}-app1`.

## Identity

| Item | Value |
|---|---|
| Step | 48, Release Image Definition |
| Phase | G, Platform and Launch |
| Carried out by | Claude Code, with the skills below |
| Runs for | The run `app3`, once per product |
| Previous step | 47 |
| Next step | None: the run `app3` ends here |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | High |
| Conditional | No. A later release changes only `requirements.txt` and `release-pins.yaml`, at Step 42 |

## Inputs

| Input | Where |
|---|---|
| The release tag | The receipt of App 1's latest finished Step 41, `{slug}-project-library\pdlf-outputs\f41\{slug}-f41-{its run}-receipt.md`, line `Release tag:`; normally the run `app1` |
| App 1 at the tag, with its `.env` and tests | `C:\dev\dev-{slug}\{slug}-app1` |
| App 3 | `C:\dev\dev-{slug}\{slug}-app3`, from Step 47 |
| App 2 | `C:\dev\dev-{slug}\{slug}-app2`, from Step 11; only its `package_name` is read |
| The empty release repository | `C:\dev\dev-{slug}\{slug}-deploy`, from Step 11 |
| Image mode and pinned tools | [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md), sections 3 and 9 |
| The method | [[[default:specifications-global/spec-client-app-and-deploy\|Client App and Deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md), sections 3 and 4 |
| The container | [[[default:specifications-global/spec-client-instance-hosting\|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md), section 3 |
| The report | [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-072/specification\|f-072]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-072/specification.md), sections 1.1 and 1.7 |

## Fixed values

| Thing | Value |
|---|---|
| Image | `ghcr.io/sassycomapp/{slug}:{tag}`, public, run by digest |
| Base image | `anvilworks/anvil-app-server` 1.18.0, by the digest in the `Dockerfile` |
| Server code Python in the image | 3.11 |
| Signing | cosign, keyless, by `build.yml` |
| Signature identity | `https://github.com/sassycomapp/{slug}-deploy/.github/workflows/build.yml@refs/tags/{tag}` |
| Signature issuer | `https://token.actions.githubusercontent.com` |
| Report address | `https://mgmt.mybizz.live/_/api/build/report` |
| Report secret | `MGMT_REPORT_TOKEN`, entered at Step 50 |
| Source secret | `SOURCE_READ_TOKEN`, only where `{slug}-app2`, `{slug}-app3` or `m3-custom-theme` is private |
| Registry | The last three releases by version number, every image Mgmt names as in use, and their signatures |
| Operating system fixes | Applied at every build, within the base image's own Linux release |

## What goes into the image

Of App 3, App 2 and each dependency of App 2: `anvil.yaml`, `__init__.py`, `client_code`, `server_code` and `theme`. Left out: `tests`, `__pycache__`, `.git`, every `.md` file and `theme/assets/docs`. App 3 takes App 2's `theme`, because the App Server shows the main app's theme.

## Client settings the start script reads

The App Server's account is in group 10900, which may read the mounted settings file (`mb-5-mgmt` f-074 specification 1.1 step 8). Two lines of the file, each a quoted string on one line: `container-secret-key` and `container-live-object-key`. The script writes each into the App Server's data folder and gives the App Server the settings without them. `JAVA_TOOL_OPTIONS`, where set on the container, replaces the 400 MB Java cap.

## The report to Mgmt

The body of `POST /_/api/build/report`, with the token as a bearer token:

| Key | Holds |
|---|---|
| `kind` | `build` or `scan` |
| `tag`, `digest` | The image |
| `findings` | A list of `id`, `package`, `severity` (`high`, `critical`, `unknown`, or lower with `cvss_score` 7 or more), `cvss_score`, `fix_released_at` (empty: the scanner gives no date). Only findings the vendor has fixed |
| `end_of_life` | A list of `name`, `version`, `ended` |

The answer holds `digests_in_use`, a list of image digests. An answer without it stops the workflow before the registry is cleaned.

## `requirements.txt`

Every line of `server_code/requirements.txt` of App 1 at the tag and of each of App 1's dependencies, each at its exact version, without repeats. No other package. Two different versions of one package is a deviation.

## Values filled in when the files are written

| Placeholder | Value |
|---|---|
| `{slug}` and `__SLUG__` | The product |
| `__CHECKOUT_COMMIT__` | The commit of `actions/checkout` v5.0.0: `git ls-remote https://github.com/actions/checkout refs/tags/v5.0.0` |
| `__M3_COMMIT__` | The commit of `master` of `m3-custom-theme` the tag was tested with: `git -C /mnt/c/dev/dev-m3-custom-theme/m3-custom-theme rev-parse origin/master`, after `git fetch` |
| `__ROUTING_COMMIT__` | The commit of the Routing version App 1's `anvil.yaml` names: `git ls-remote https://github.com/anvil-works/routing refs/tags/{version_tag}^{}`, or without `^{}` where that prints nothing |

`release-pins.yaml` holds one entry for each dependency of App 1's `anvil.yaml` at the tag, and no other: an app without Routing has no `routing` entry.

## `.gitignore`

The file from Step 11 is kept. The lines `__pycache__/` and `.pytest_cache/` are added where missing.

## The files of `{slug}-deploy`

`requirements.txt`, `.gitignore` and the 12 files below. Each is written exactly as printed, with the placeholders filled in.

### `README.md`

````markdown
# {slug}-deploy — the release image of {slug}

**No application code, no key and no client's settings here.** The application's code lives
in `{slug}-app2`, the tables in `{slug}-app3`, and every client's settings and keys on the
server only.

- `.github/workflows/build.yml` builds, signs, scans and reports the image when a tag
  `vMAJOR.MINOR.PATCH` is pushed. `{slug}-app2` and `{slug}-app3` carry the same tag first.
  A tag is never moved or used twice.
- `.github/workflows/scan.yml` scans every stored release each Monday, or by hand with
  `gh workflow run scan.yml`.
- The image is `ghcr.io/sassycomapp/{slug}`, run by digest. Verify its signature with:
  `cosign verify ghcr.io/sassycomapp/{slug}@sha256:DIGEST --certificate-oidc-issuer https://token.actions.githubusercontent.com --certificate-identity https://github.com/sassycomapp/{slug}-deploy/.github/workflows/build.yml@refs/tags/TAG`
- A change of the App Server version or of any pinned tool is the developer's decision.
````

### `Dockerfile`

```dockerfile
# The release image: Anvil's official App Server image, version 1.18.0, with the
# product's apps. Changing the version or digest is the developer's decision.
FROM anvilworks/anvil-app-server@sha256:ce64e7c6c31416d97a3b8319772aa0d23b3e01db6058125e7d7c30cab934d9ef
USER root
# The group that may read the client's settings file (mb-5-mgmt f-074).
RUN groupadd --gid 10900 anvil-settings && usermod -aG anvil-settings anvil
RUN apt-get update && apt-get upgrade -y --no-install-recommends && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /tmp/requirements.txt
RUN python3 -c "import sys; assert sys.version_info[:2] == (3, 11), sys.version" \
 && (python3 -m pip --version || (apt-get update && apt-get install -y --no-install-recommends python3-pip && rm -rf /var/lib/apt/lists/*)) \
 && python3 -m pip install --no-cache-dir --break-system-packages -r /tmp/requirements.txt \
 && rm /tmp/requirements.txt
COPY --chown=anvil:anvil apps /apps
COPY apps.args /apps.args
COPY start.sh /start.sh
RUN PYTHONPYCACHEPREFIX=/tmp/pyc python3 -m compileall -q /apps && rm -rf /tmp/pyc
USER anvil
ENTRYPOINT ["bash", "/start.sh"]
```

### `start.sh`

```bash
#!/usr/bin/env bash
# Starts one client's App Server. The settings file is mounted read-only.
set -euo pipefail

SETTINGS=${SETTINGS:-/anvil-settings/config.yaml}
DATA=${DATA:-/anvil-data}
APP_ARGS=${APP_ARGS:-/apps.args}
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:--Xmx400m}"

umask 077
mkdir -p "$DATA"
# The client's two container keys, where the settings hold them.
for pair in container-secret-key:secret.key container-live-object-key:anvil-live-object-key.txt; do
  value=$(sed -n "s/^${pair%%:*}:[[:space:]]*\"\{0,1\}\([^\"]*\)\"\{0,1\}[[:space:]]*\$/\1/p" "$SETTINGS" | head -1)
  if [ -n "$value" ]; then
    printf '%s' "$value" > "$DATA/${pair#*:}"
  fi
done
# The App Server is given the settings without those two lines.
CONFIG=$(mktemp)
grep -vE '^container-(secret|live-object)-key:' "$SETTINGS" > "$CONFIG" || true

mapfile -t apps < "$APP_ARGS"
exec anvil-app-server --data-dir "$DATA" --config-file "$CONFIG" "${apps[@]}"
```

### `build_context.py`

```python
"""Assemble the folder Docker builds the release image from.

Usage: python build_context.py --app3 DIR --app2 DIR --dep m3=DIR [--dep routing=DIR]
       --out DIR [--as-package NAME]
--as-package is for the trial only: --app2 is then App 1's tree at the tag, put in
App 2's place under App 2's package name.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
PARTS = ("anvil.yaml", "__init__.py", "client_code", "server_code", "theme")


def left_out(folder, names):
    out = {n for n in names if n in ("__pycache__", "tests", ".git") or n.endswith((".md", ".pyc"))}
    if Path(folder).name == "assets" and "docs" in names:
        out.add("docs")
    return out


def copy_app(source, target):
    target.mkdir(parents=True)
    for part in PARTS:
        item = Path(source) / part
        if item.is_dir():
            shutil.copytree(item, target / part, ignore=left_out)
        elif item.is_file():
            shutil.copy2(item, target / part)


def manifest(folder):
    return yaml.safe_load((Path(folder) / "anvil.yaml").read_text(encoding="utf-8"))


def rename(app, old, new):
    path = app / "anvil.yaml"
    text = path.read_text(encoding="utf-8")
    for key in ("name", "package_name"):
        text = re.sub(rf"(?m)^{key}:.*$", f"{key}: {new}", text)
    path.write_text(text, encoding="utf-8")
    # Forms are named with the app's package in their templates.
    for template in (app / "client_code").rglob("form_template.*"):
        body = template.read_text(encoding="utf-8")
        template.write_text(re.sub(rf"\b{re.escape(old)}(?=[.:])", new, body), encoding="utf-8")


def build(app3, app2, deps, out, as_package=None):
    out = Path(out)
    if out.exists():
        raise SystemExit(f"{out} already exists")
    m3app, m2app = manifest(app3), manifest(app2)
    name3 = m3app["package_name"]
    name2 = as_package or m2app["package_name"]
    links = m3app.get("dependencies") or []
    if len(links) != 1:
        raise SystemExit("App 3 must depend on App 2 and on nothing else")
    args = ["--app", f"/apps/{name3}", "--dep-id", f"{links[0]['dep_id']}={name2}"]
    for dep in m2app.get("dependencies") or []:
        package = dep["resolution_hints"]["package_name"]
        if package not in deps:
            raise SystemExit(f"no folder given for the dependency {package}")
        copy_app(deps[package], out / "apps" / package)
        args += ["--dep-id", f"{dep['dep_id']}={package}"]
    copy_app(app3, out / "apps" / name3)
    copy_app(app2, out / "apps" / name2)
    if as_package:
        rename(out / "apps" / name2, m2app["package_name"], name2)
    # The theme is the main app's: App 3 gets App 2's.
    theme = out / "apps" / name3 / "theme"
    shutil.rmtree(theme, ignore_errors=True)
    if (out / "apps" / name2 / "theme").is_dir():
        shutil.copytree(out / "apps" / name2 / "theme", theme)
    (out / "apps.args").write_text("\n".join(args) + "\n", encoding="utf-8")
    for name in ("Dockerfile", "requirements.txt", "start.sh"):
        shutil.copy2(HERE / name, out / name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app3", required=True)
    ap.add_argument("--app2", required=True)
    ap.add_argument("--dep", action="append", default=[], help="package=folder")
    ap.add_argument("--out", required=True)
    ap.add_argument("--as-package")
    a = ap.parse_args()
    build(a.app3, a.app2, dict(d.split("=", 1) for d in a.dep), a.out, a.as_package)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### `checks/release_checks.py`

```python
"""The release checks. A failed check stops the build.

Usage: python checks/release_checks.py --app3 DIR --app2 DIR [--dep DIR ...]
       --requirements FILE --tag vX.Y.Z
--app3 is a full clone: the previous release's tables are read from its tags.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

import yaml

RELEASE = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
STARTUP = {"client_code/Startup.py", "client_code/Startup/__init__.py"}


def app3_is_empty(app3):
    """App 3 holds the startup module and no form or server module."""
    app3, found = Path(app3), []
    for folder in ("client_code", "server_code"):
        for path in sorted((app3 / folder).rglob("*")):
            name = path.relative_to(app3).as_posix()
            if path.is_dir() or "__pycache__" in name:
                continue
            if name in STARTUP or name == "server_code/requirements.txt":
                continue
            if path.name == "__init__.py" and not path.read_bytes().strip():
                continue
            found.append(f"App 3 holds {name}")
    return found


def number(tag):
    return tuple(int(n) for n in RELEASE.match(tag).groups())


def previous_tag(tags, current):
    """The highest release below this one; rehearsal versions v0.9.x do not count."""
    lower = [t for t in tags if RELEASE.match(t) and not t.startswith("v0.9.")
             and number(t) < number(current)]
    return max(lower, key=number) if lower else None


def table_changes(old, new):
    """Tables and columns removed, renamed or retyped since the previous release."""
    found = []
    new_tables = new.get("db_schema") or {}
    for table, spec in (old.get("db_schema") or {}).items():
        if table not in new_tables:
            found.append(f"table removed or renamed: {table}")
            continue
        columns = {c["name"]: c for c in new_tables[table].get("columns") or []}
        for column in spec.get("columns") or []:
            now = columns.get(column["name"])
            if now is None:
                found.append(f"column removed or renamed: {table}.{column['name']}")
            elif (now.get("type"), now.get("target")) != (column.get("type"), column.get("target")):
                found.append(f"column retyped: {table}.{column['name']}")
    return found


def pins(text):
    """name -> version of a requirements file; an unpinned line has version None."""
    out = {}
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if line:
            name, _, version = line.partition("==")
            out[re.sub(r"[-_.]+", "-", name.strip().lower())] = version.strip() or None
    return out


def packages(app_folders, requirements):
    """Every package the apps need is installed, at the same version."""
    have, found = pins(Path(requirements).read_text(encoding="utf-8")), []
    for folder in app_folders:
        wanted = Path(folder) / "server_code" / "requirements.txt"
        if not wanted.exists():
            continue
        for name, version in pins(wanted.read_text(encoding="utf-8")).items():
            if version is None:
                found.append(f"{Path(folder).name}: package not pinned: {name}")
            elif have.get(name) != version:
                found.append(f"requirements.txt lacks {name}=={version}")
    return found


def git(folder, *args):
    return subprocess.run(["git", "-C", str(folder), *args], check=True,
                          capture_output=True).stdout.decode("utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app3", required=True)
    ap.add_argument("--app2", required=True)
    ap.add_argument("--dep", action="append", default=[])
    ap.add_argument("--requirements", required=True)
    ap.add_argument("--tag", required=True)
    a = ap.parse_args()
    if not RELEASE.match(a.tag):
        print(f"not a release tag: {a.tag}")
        return 1
    found = app3_is_empty(a.app3) + packages([a.app2, *a.dep], a.requirements)
    previous = previous_tag(git(a.app3, "tag", "-l").split(), a.tag)
    if previous is None:
        print("table changes: first release")
    else:
        old = yaml.safe_load(git(a.app3, "show", f"{previous}:anvil.yaml"))
        new = yaml.safe_load((Path(a.app3) / "anvil.yaml").read_text(encoding="utf-8"))
        found += table_changes(old, new)
        print(f"table changes: compared with {previous}")
    for line in found:
        print(f"FAILED: {line}")
    if not found:
        print("release checks passed")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
```

### `checks/tests/test_release_checks.py`

```python
"""Each release check stops a bad example."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "checks")]
import build_context  # noqa: E402
import release_checks as checks  # noqa: E402
import release_tools as tools  # noqa: E402


def write(root, name, text=""):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def table(*columns):
    return {"db_schema": {"orders": {"columns": [{"name": n, "type": t} for n, t in columns]}}}


def test_empty_app3_passes(tmp_path):
    write(tmp_path, "client_code/Startup.py", "pass")
    write(tmp_path, "server_code/requirements.txt", "plotly==6.0.0")
    assert checks.app3_is_empty(tmp_path) == []


@pytest.mark.parametrize("name", ["client_code/Home/form_template.html",
                                  "client_code/Other.py", "server_code/orders.py"])
def test_app3_with_code_is_stopped(tmp_path, name):
    write(tmp_path, name, "x = 1")
    assert checks.app3_is_empty(tmp_path)


@pytest.mark.parametrize("new", [{"db_schema": {}}, table(("total", "number")),
                                 table(("total", "string"), ("note", "string"))])
def test_table_change_is_stopped(new):
    assert checks.table_changes(table(("total", "number"), ("note", "string")), new)


def test_added_column_passes():
    old, new = table(("total", "number")), table(("total", "number"), ("note", "string"))
    assert checks.table_changes(old, new) == []


def test_previous_release():
    tags = ["v0.9.0", "v0.9.1", "v1.0.0", "v1.0.1", "v1.1.0"]
    assert checks.previous_tag(tags, "v1.1.0") == "v1.0.1"
    assert checks.previous_tag(tags, "v1.0.0") is None
    assert checks.previous_tag(tags, "v0.9.0") is None


@pytest.mark.parametrize("have", ["", "reportlab==4.0.0"])
def test_missing_package_is_stopped(tmp_path, have):
    write(tmp_path, "app/server_code/requirements.txt", "reportlab==4.4.0")
    write(tmp_path, "requirements.txt", have)
    assert checks.packages([tmp_path / "app"], tmp_path / "requirements.txt")


def version(n, *tags):
    return {"id": n, "name": f"sha256:{n:02d}", "metadata": {"container": {"tags": list(tags)}}}


def test_cleanup_keeps_three_releases_those_in_use_and_their_signatures():
    versions = [version(1, "v1.0.0"), version(2, "v1.1.0"), version(3, "v1.2.0"),
                version(4, "v1.3.0"), version(5, "v0.9.0"), version(6, "sha256-02"),
                version(7, "sha256-05"), version(8)]
    keep = tools.keep_set(versions, ["sha256:01"],
                          lambda d: ["sha256:08"] if d == "sha256:06" else [])
    assert keep == {"sha256:01", "sha256:02", "sha256:03", "sha256:04", "sha256:06", "sha256:08"}


def test_findings_and_end_of_life():
    trivy = {"Metadata": {"OS": {"Family": "debian", "Name": "11", "EOSL": True}},
             "Results": [{"Vulnerabilities": [
                 {"VulnerabilityID": "A", "PkgName": "p", "Severity": "LOW"},
                 {"VulnerabilityID": "B", "PkgName": "p", "Severity": "HIGH"}]}]}
    assert [f["id"] for f in tools.findings(trivy)] == ["B"]
    cycles = [("python", "3.11", "2027-10-31"), ("java", "8", True)]
    assert [o["name"] for o in tools.end_of_life(trivy, cycles, "2026-12-26")] == ["debian", "java"]


def test_mgmt_answer_without_a_list_is_stopped():
    with pytest.raises(SystemExit):
        tools.digests_of({})


def app(root, name, deps="[]", templates=None):
    write(root, "anvil.yaml", f"name: {name}\npackage_name: {name}\ndependencies: {deps}\n")
    write(root, "tests/test_x.py")
    write(root, "theme/assets/docs/notes.txt")
    write(root, "theme/assets/theme.css", name)
    for path, text in (templates or {}).items():
        write(root, path, text)


def test_build_context(tmp_path):
    app(tmp_path / "app3", "p_app3", "[{dep_id: d2, resolution_hints: {package_name: x}}]")
    app(tmp_path / "app1", "p_app1", "[{dep_id: dm, resolution_hints: {package_name: m3}}]",
        {"client_code/Home/form_template.html": '<div layout="p_app1.layouts.Main">'})
    app(tmp_path / "m3", "m3")
    out = tmp_path / "out"
    build_context.build(tmp_path / "app3", tmp_path / "app1", {"m3": tmp_path / "m3"}, out, "p_app2")
    apps = out / "apps"
    assert (out / "apps.args").read_text().split() == [
        "--app", "/apps/p_app3", "--dep-id", "d2=p_app2", "--dep-id", "dm=m3"]
    template = apps / "p_app2/client_code/Home/form_template.html"
    assert 'layout="p_app2.layouts.Main"' in template.read_text()
    assert (apps / "p_app3/theme/assets/theme.css").read_text() == "p_app1"
    assert not list(apps.rglob("tests")) and not list(apps.rglob("docs"))
    assert {"Dockerfile", "requirements.txt", "start.sh"} <= {p.name for p in out.iterdir()}
```

### `release_tools.py`

```python
"""End-of-life software, the report to Mgmt and the registry clean-up.

Usage:
  python release_tools.py eol --trivy trivy.json --python 3.11 --java 21 --out eol.json
  python release_tools.py report --kind build|scan --tag T --digest sha256:... --trivy trivy.json
      --eol eol.json --out in-use.json
  python release_tools.py list --owner sassycomapp --package SLUG      prints "tag digest" lines
  python release_tools.py cleanup --owner sassycomapp --package SLUG --in-use in-use.json
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.request

REPORT_URL = "https://mgmt.mybizz.live/_/api/build/report"
EOL_URL = "https://endoflife.date/api/{}/{}.json"
RELEASE = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
KEEP = 3


def get_json(url):
    with urllib.request.urlopen(url, timeout=30) as answer:
        return json.load(answer)


def findings(trivy):
    """High, critical and unrated vulnerabilities that the vendor has fixed."""
    out = {}
    for result in trivy.get("Results") or []:
        for v in result.get("Vulnerabilities") or []:
            score = max((s.get("V3Score", 0) for s in (v.get("CVSS") or {}).values()), default=None)
            severity = v.get("Severity", "UNKNOWN")
            if severity in ("HIGH", "CRITICAL", "UNKNOWN") or (score or 0) >= 7:
                out[(v["VulnerabilityID"], v["PkgName"])] = {
                    "id": v["VulnerabilityID"], "package": v["PkgName"],
                    "severity": severity.lower(), "cvss_score": score, "fix_released_at": None}
    return list(out.values())


def end_of_life(trivy, cycles, today):
    """cycles: (name, cycle, the date support ends, or False/True)."""
    out = []
    os_data = (trivy.get("Metadata") or {}).get("OS") or {}
    if os_data.get("EOSL"):
        out.append({"name": os_data.get("Family", "os"), "version": os_data.get("Name", ""), "ended": None})
    for name, cycle, ended in cycles:
        if ended is True or (isinstance(ended, str) and ended <= today):
            out.append({"name": name, "version": cycle, "ended": ended if ended is not True else None})
    return out


def report_body(kind, tag, digest, trivy, eol):
    return {"kind": kind, "tag": tag, "digest": digest, "findings": findings(trivy), "end_of_life": eol}


def digests_of(answer):
    found = answer.get("digests_in_use")
    if not isinstance(found, list):
        raise SystemExit("Mgmt's answer holds no list digests_in_use")
    return found


def send(body, token):
    request = urllib.request.Request(
        REPORT_URL, data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        return digests_of(json.load(answer))


def releases(versions):
    """(tag, digest) of every release image, newest first by version number."""
    out = [(t, v["name"]) for v in versions for t in v["metadata"]["container"]["tags"] if RELEASE.match(t)]
    return sorted(out, key=lambda r: tuple(int(n) for n in RELEASE.match(r[0]).groups()), reverse=True)


def keep_set(versions, in_use, children):
    """The digests that stay: the last three releases, those in use, their signatures."""
    kept = {d for _, d in releases(versions)[:KEEP]} | set(in_use)
    signatures = set()
    for v in versions:
        for tag in v["metadata"]["container"]["tags"]:
            if any(tag.startswith("sha256-" + d.split(":")[1]) for d in kept):
                signatures.add(v["name"])
    out = kept | signatures
    for digest in list(out):
        if any(v["name"] == digest for v in versions):
            out |= set(children(digest))
    return out


def gh(*args):
    return subprocess.run(["gh", "api", *args], check=True, capture_output=True).stdout.decode()


def package_path(owner, package):
    kind = json.loads(gh(f"users/{owner}"))["type"]
    scope = "orgs" if kind == "Organization" else "users"
    return f"{scope}/{owner}/packages/container/{package}"


def list_versions(path):
    """Every version of the package; an empty list where nothing is published yet."""
    try:
        text = gh("--paginate", f"{path}/versions?per_page=100", "--jq", ".[]")
    except subprocess.CalledProcessError as error:
        if b"404" in error.stderr:
            return []
        raise
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def child_digests(image):
    def of(digest):
        raw = subprocess.run(["docker", "buildx", "imagetools", "inspect", "--raw", f"{image}@{digest}"],
                             check=True, capture_output=True).stdout
        return [m["digest"] for m in json.loads(raw).get("manifests", [])]
    return of


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("eol")
    for flag in ("--trivy", "--python", "--java", "--out"):
        e.add_argument(flag, required=True)
    r = sub.add_parser("report")
    for flag in ("--kind", "--tag", "--digest", "--trivy", "--eol", "--out"):
        r.add_argument(flag, required=True)
    ls = sub.add_parser("list")
    for flag in ("--owner", "--package"):
        ls.add_argument(flag, required=True)
    c = sub.add_parser("cleanup")
    for flag in ("--owner", "--package", "--in-use"):
        c.add_argument(flag, required=True)
    a = ap.parse_args()

    def load(path):
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)

    if a.cmd == "eol":
        today = datetime.date.today().isoformat()
        cycles = [(name, cycle, get_json(EOL_URL.format(name, cycle))["eol"])
                  for name, cycle in (("python", a.python), ("eclipse-temurin", a.java))]
        out = end_of_life(load(a.trivy), cycles, today)
        with open(a.out, "w", encoding="utf-8") as handle:
            json.dump(out, handle)
        print(f"end of life: {out or 'none'}")
    elif a.cmd == "report":
        body = report_body(a.kind, a.tag, a.digest, load(a.trivy), load(a.eol))
        in_use = send(body, os.environ["MGMT_REPORT_TOKEN"])
        with open(a.out, "w", encoding="utf-8") as handle:
            json.dump(in_use, handle)
        print(f"reported {a.tag}: {len(body['findings'])} findings; {len(in_use)} digests in use")
    elif a.cmd == "list":
        for tag, digest in releases(list_versions(package_path(a.owner, a.package))):
            print(tag, digest)
    else:
        path = package_path(a.owner, a.package)
        versions = list_versions(path)
        image = f"ghcr.io/{a.owner}/{a.package}"
        keep = keep_set(versions, load(a.in_use), child_digests(image))
        for v in versions:
            if v["name"] not in keep:
                gh("-X", "DELETE", f"{path}/versions/{v['id']}")
                print(f"deleted {v['name']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### `tools.sh`

```bash
#!/usr/bin/env bash
# cosign and trivy at Mybizz's pinned versions, each refused unless its SHA-256 matches.
set -euo pipefail
bin="$RUNNER_TEMP/bin"
mkdir -p "$bin"
cd "$bin"
curl -fsSLo cosign https://github.com/sigstore/cosign/releases/download/v3.1.7/cosign-linux-amd64
echo "51c91de4d1a42872db0067b48518175e8cb08f6c1d53c21bdc8cb1c552f53afe  cosign" | sha256sum -c
curl -fsSLo trivy.tar.gz https://github.com/aquasecurity/trivy/releases/download/v0.77.0/trivy_0.77.0_Linux-64bit.tar.gz
tar -xzf trivy.tar.gz trivy
echo "ced1c210b96d6c27142c6d08b2abcd5a818cc3248c9d98deb23e8f93ed39ac37  trivy" | sha256sum -c
chmod +x cosign trivy
echo "$bin" >> "$GITHUB_PATH"
python3 -m pip install --quiet --break-system-packages pyyaml==6.0.3
```

### `scan.sh`

```bash
#!/usr/bin/env bash
# Verify one release image's signature, scan it and report it to Mgmt.
# Usage: scan.sh build|scan TAG DIGEST
set -euo pipefail
kind=$1 tag=$2 digest=$3
image="ghcr.io/$GITHUB_REPOSITORY_OWNER/$SLUG"
cosign verify "$image@$digest" \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  --certificate-identity "https://github.com/$GITHUB_REPOSITORY/.github/workflows/build.yml@refs/tags/$tag" > /dev/null
trivy image --scanners vuln --ignore-unfixed --format json --output trivy.json "$image@$digest"
docker pull --quiet "$image@$digest"
python=$(docker run --rm --entrypoint python3 "$image@$digest" -c 'import sys; print("%d.%d" % sys.version_info[:2])')
java=$(docker run --rm --entrypoint java "$image@$digest" -version 2>&1 | sed -n 's/.*version "\([0-9]*\).*/\1/p' | head -1)
python3 release_tools.py eol --trivy trivy.json --python "$python" --java "$java" --out eol.json
python3 release_tools.py report --kind "$kind" --tag "$tag" --digest "$digest" \
  --trivy trivy.json --eol eol.json --out in-use.json
```

### `release-pins.yaml`

```yaml
# The exact commit of each dependency of App 2 that the image is built with.
m3:
  repo: sassycomapp/m3-custom-theme
  commit: __M3_COMMIT__
routing:
  repo: anvil-works/routing
  commit: __ROUTING_COMMIT__
```

### `.github/workflows/build.yml`

```yaml
name: build
on:
  push:
    tags: ["v[0-9]+.[0-9]+.[0-9]+"]
permissions:
  contents: read
  packages: write
  id-token: write
concurrency:
  group: registry
  cancel-in-progress: false
jobs:
  build:
    runs-on: ubuntu-24.04
    env:
      TAG: ${{ github.ref_name }}
      SLUG: __SLUG__
      GH_TOKEN: ${{ secrets.SOURCE_READ_TOKEN || github.token }}
    steps:
      - uses: actions/checkout@__CHECKOUT_COMMIT__
      - name: Tools
        run: bash tools.sh
      - name: Sources
        run: |
          for app in app2 app3; do
            gh repo clone "$GITHUB_REPOSITORY_OWNER/$SLUG-$app" "src/$app"
            git -C "src/$app" checkout --quiet "tags/$TAG"
          done
          python3 -c 'import yaml; [print(n, p["repo"], p["commit"]) for n, p in yaml.safe_load(open("release-pins.yaml")).items()]' > pins.txt
          while read -r name repo commit; do
            gh repo clone "$repo" "src/dep/$name"
            git -C "src/dep/$name" checkout --quiet "$commit"
          done < pins.txt
      - name: Release checks
        run: |
          deps=()
          for dir in src/dep/*; do deps+=(--dep "$dir"); done
          python3 checks/release_checks.py --app3 src/app3 --app2 src/app2 "${deps[@]}" \
            --requirements requirements.txt --tag "$TAG"
      - name: Sign in to the registry
        run: echo "${{ github.token }}" | docker login ghcr.io -u "$GITHUB_ACTOR" --password-stdin
      - name: Build, store and sign
        run: |
          image="ghcr.io/$GITHUB_REPOSITORY_OWNER/$SLUG"
          # An image already stored under this tag is kept: a tag is never rebuilt.
          if ! docker buildx imagetools inspect "$image:$TAG" > /dev/null 2>&1; then
            deps=()
            while read -r name repo commit; do deps+=(--dep "$name=src/dep/$name"); done < pins.txt
            python3 build_context.py --app3 src/app3 --app2 src/app2 "${deps[@]}" --out context
            docker build --provenance=false \
              --label "org.opencontainers.image.source=https://github.com/$GITHUB_REPOSITORY" \
              -t "$image:$TAG" context
            docker push "$image:$TAG"
          fi
          digest=$(docker buildx imagetools inspect "$image:$TAG" --format '{{.Manifest.Digest}}')
          echo "DIGEST=$digest" >> "$GITHUB_ENV"
          echo "Image: $image:$TAG@$digest" >> "$GITHUB_STEP_SUMMARY"
          cosign sign --yes "$image@$digest"
      - name: Verify, scan and report
        env:
          MGMT_REPORT_TOKEN: ${{ secrets.MGMT_REPORT_TOKEN }}
        run: bash scan.sh build "$TAG" "$DIGEST"
      - name: Clean the registry
        env:
          GH_TOKEN: ${{ github.token }}
        run: python3 release_tools.py cleanup --owner "$GITHUB_REPOSITORY_OWNER" --package "$SLUG" --in-use in-use.json
```

### `.github/workflows/scan.yml`

```yaml
name: scan
on:
  schedule:
    - cron: "17 4 * * 1"
  workflow_dispatch: {}
permissions:
  contents: read
  packages: write
  actions: write
concurrency:
  group: registry
  cancel-in-progress: false
jobs:
  scan:
    runs-on: ubuntu-24.04
    env:
      SLUG: __SLUG__
      GH_TOKEN: ${{ github.token }}
    steps:
      - uses: actions/checkout@__CHECKOUT_COMMIT__
      - name: Keep the schedule switched on
        run: gh workflow enable scan.yml --repo "$GITHUB_REPOSITORY"
      - name: Tools
        run: bash tools.sh
      - name: Sign in to the registry
        run: echo "${{ github.token }}" | docker login ghcr.io -u "$GITHUB_ACTOR" --password-stdin
      - name: Scan and report every stored release, then clean
        env:
          MGMT_REPORT_TOKEN: ${{ secrets.MGMT_REPORT_TOKEN }}
        run: |
          python3 release_tools.py list --owner "$GITHUB_REPOSITORY_OWNER" --package "$SLUG" > releases.txt
          if [ ! -s releases.txt ]; then echo "nothing to scan"; exit 0; fi
          failed=0
          while read -r tag digest; do
            bash scan.sh scan "$tag" "$digest" < /dev/null || failed=1
          done < releases.txt
          if [ "$failed" = 1 ]; then exit 1; fi
          python3 release_tools.py cleanup --owner "$GITHUB_REPOSITORY_OWNER" --package "$SLUG" --in-use in-use.json
```

## Outputs

| Output | Where | Read by |
|---|---|---|
| `{slug}-deploy`, committed | GitHub `sassycomapp/{slug}-deploy` | 50, 42 |
| Trial record | `pdlf-outputs\g48\{slug}-g48-{run}-trial.md` | David, 46 |
| Results | `pdlf-outputs\g48\{slug}-g48-{run}-results.md` | David |
| Test results | `pdlf-outputs\g48\{slug}-g48-{run}-checks.xml`, with the files the reference names | David |
| Findings | `triage_findings`, from Sentinel | David |
| Ledger | the Step 48 `steps` row; its BFT record | 50 |
| Step Receipt | `pdlf-outputs\g48\{slug}-g48-{run}-receipt.md` | David |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `48` |
| `sort_order` | 48 |
| `phase` | `G` |
| `step_type` | `skill` |
| `skill_family` | `claude-code` |
| `run` | From the entry record (`app3`) |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `complete` when every test passes and David's commit is on GitHub |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\g48\{slug}-g48-{run}-results.md` |
| `inputs_used` | Step 47; Step 41 of `app1` |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (client app and deploy, client instance hosting, deployment); `security-global\cloud\`, `security-global\secrets\`; `test-suite\` |
| The project | `docs-local\{slug}-architecture-reference.md`; `pdlf-outputs\f41\`, `g47\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `tdd` | Running each release check against its bad example, and test-first for any change a check needs |
| `secure-software-engineering` | The two workflows: permissions, pinned actions and tools, secrets |
| `mb-sentinel-review` | The Sentinel review of the step |
| `wizard` | David's numbered list for his hand actions |
| `ts_local.sh` | The trial image on this computer |
| `trivy` | Scanning the trial image |
| `gitleaks` | The secret scan of the repository |

## Links

- **Governs:** [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) (the image); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (the container); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (releases); [[[pdlf:pdlf-library/policy-local/pol-anvil-platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) (what may be done in Anvil); [[[default:security-global/secrets/sec-master-encryption-key-protection]]](C:/dev/project-library-global/security-global/secrets/sec-master-encryption-key-protection.md) (the encryption key); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b11-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md) (the empty repository); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (the release tag); [[[pdlf:app-factory/phase-g-platform-and-launch/g47-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-config.md) (App 3); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/how-to/app-server/_index]]](C:/dev/project-library-global/anvil-docs/how-to/app-server/_index.md) (the App Server); [[[default:anvil-docs/workflows/security/encrypting-secret-data]]](C:/dev/project-library-global/anvil-docs/workflows/security/encrypting-secret-data.md) (App Secrets); [[[default:anvil-docs/deployment/dependencies]]](C:/dev/project-library-global/anvil-docs/deployment/dependencies.md) (dependencies in the image); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-g-platform-and-launch/g48-test-spec]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-test-spec.md).
- **Topics:** PDLF; hosting; security.

#!/usr/bin/env python3
"""Checks app profiles: the JSON Schema, plus the rules a schema can't express (the same ones
MacServ applies before it uses a profile).

    python3 tools/check_profiles.py profiles/*.yaml examples/*.yaml

Needs PyYAML and jsonschema (pip install pyyaml jsonschema).
"""
import json
import os
import re
import sys

import jsonschema
import yaml

FIXED = {
    "site.url", "site.domain", "site.scheme", "site.https", "admin.user", "admin.email", "admin.password",
    "postgres.url", "postgres.host", "postgres.port", "postgres.database", "postgres.user", "postgres.password",
    "valkey.url", "valkey.host", "valkey.port", "valkey.password", "valkey.database", "mac.host", "mac.timezone",
}
# Apps MacServ comes with: a profile here can't replace them, so it would never be used.
# Apps MacServ comes with a profile for: a profile here with the same id replaces MacServ's when
# its version is higher. Only these may use after_start, and only the step MacServ's own has.
INCLUDED = {"nextcloud", "vaultwarden", "paperless", "docmost", "immich"}
AFTER_START = {"immich": "immich"}
PLACEHOLDER = re.compile(r"\{\{\s*([a-z0-9_.]+)\s*\}\}")


def problems(path, schema, seen):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if len(text.encode()) > 64_000:
        return ["is too big (64 KB at most)"]
    try:
        profile = yaml.safe_load(text)
    except yaml.YAMLError as error:
        return [f"isn't valid YAML: {error}"]
    found = [f"{'/'.join(map(str, e.path)) or 'profile'}: {e.message}"
             for e in jsonschema.Draft202012Validator(schema).iter_errors(profile)]
    if found:
        return found
    app_id, c = profile["id"], profile["container"]
    if path.startswith("profiles/") or "/profiles/" in path:
        if os.path.basename(path) != f"{app_id}.yaml":
            found.append(f"should be named {app_id}.yaml, after its id")
        if "version" not in profile:
            found.append("needs a version (1 for a new profile; add 1 with each change)")
        if c.get("after_start") is not None and AFTER_START.get(app_id) != c.get("after_start"):
            found.append("after_start is only for MacServ's own apps, with the step MacServ's own profile has")
        if app_id in seen:
            found.append(f"“{app_id}” is also the id of {seen[app_id]}")
        seen[app_id] = path
    secrets, needs, fields = c.get("secrets", []), c.get("needs", []), profile.get("fields", [])
    paths = [item["path"] for item in c.get("volumes", []) + c.get("folders", [])]
    for p in paths:
        if ".." in p.split("/") or "//" in p or (p != "/" and p.endswith("/")):
            found.append(f"“{p}” isn't a clean path in the container")
    if len(paths) != len(set(paths)):
        found.append("a container path is used twice")
    for folder in c.get("folders", []):
        if "choose" in folder and not folder["name"]:
            found.append("a folder you can choose needs a name, not \"\"")
        if folder.get("read_only") and "choose" not in folder:
            found.append(f"read_only is for folders you choose ({folder['name']})")
    if "log_value" in c:
        try:
            if re.compile(c["log_value"]["pattern"]).groups < 1:
                found.append("log_value.pattern needs a group for the value, such as \"password: (\\S+)\"")
        except re.error as error:
            found.append(f"log_value.pattern isn't a regular expression: {error}")
    if c.get("postgres_extensions") and "postgresql" not in needs:
        found.append("postgres_extensions needs postgresql in needs")
    if "shown_secret" in c and c["shown_secret"] not in secrets:
        found.append("shown_secret must be one of its secrets")
    environment = {k: str(v) for k, v in (c.get("environment") or {}).items()}
    for name in c.get("setup_only", []):
        if name not in environment:
            found.append(f"setup_only names {name}, which isn't in its environment")
    for key, value in environment.items():
        if "\n" in value or len(value) > 4000:
            found.append(f"{key}'s value must be one line")
        for placeholder in PLACEHOLDER.findall(value):
            known = placeholder in FIXED or (placeholder.startswith("secret.") and placeholder[7:] in secrets)
            if not known:
                found.append(f"{key} uses {{{{{placeholder}}}}}, which MacServ doesn't know")
            elif placeholder.startswith("postgres.") and "postgresql" not in needs:
                found.append(f"{key} uses PostgreSQL, so add postgresql to needs")
            elif placeholder.startswith("valkey.") and "valkey" not in needs:
                found.append(f"{key} uses Valkey, so add valkey to needs")
            elif placeholder.startswith("admin.") and placeholder.replace(".", "_") not in fields:
                found.append(f"{key} uses {{{{{placeholder}}}}}, so add {placeholder.replace('.', '_')} to fields")
    return found


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "schema", "profile.schema.json")) as f:
        schema = json.load(f)
    failed, seen = False, {}
    for path in sys.argv[1:]:
        for problem in problems(path, schema, seen):
            print(f"{path}: {problem}")
            failed = True
    if not failed:
        print(f"Checked {len(sys.argv) - 1} profiles: all fine.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

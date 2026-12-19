"""Build the portable plugin and host-specific archives from public files only."""

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
SKILLS = ("start", "journal", "grill-me", "notion", "review", "develop", "report", "interview")
SHARED = (
    *(f"skills/{skill}/SKILL.md" for skill in SKILLS),
    "docs/competences.md", "docs/filing.md", "docs/route.md", "docs/connect.md",
    "docs/journey.md", "docs/workspace.md", "LICENSE",
)
OUTPUTS = {"portable": "cibse-plugin.zip", "claude": "cibse-claude.zip",
           "codex": "cibse-codex.zip"}


def build(destination, host="portable"):
    if host not in OUTPUTS:
        raise ValueError(host)
    prefix = "plugins/cibse/" if host == "codex" else ""
    with ZipFile(destination, "w", compression=ZIP_DEFLATED) as archive:
        if host == "codex":
            marketplace = {
                "name": "chartership-tools",
                "plugins": [{
                    "name": "cibse",
                    "source": {"source": "local", "path": "./plugins/cibse"},
                    "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                    "category": "Productivity",
                }],
            }
            archive.writestr(".agents/plugins/marketplace.json", json.dumps(marketplace, indent=2))
        archive.write(ROOT / "docs/plugin.md", "README.md")
        for target in ("codex", "claude"):
            if host in ("portable", target):
                name = f".{target}-plugin/plugin.json"
                archive.write(ROOT / name, prefix + name)
        for name in SHARED:
            archive.write(ROOT / name, prefix + name)


if __name__ == "__main__":
    for host, filename in OUTPUTS.items():
        build(ROOT / filename, host)
        print(filename)

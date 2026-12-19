"""Build the portable plugin and host-specific archives from public files only."""

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
SKILLS = ("start", "journal", "grill-me", "notion", "review", "develop", "report", "interview")
SHARED = (
    *(f"skills/{skill}/SKILL.md" for skill in SKILLS),
    "docs/competences.md", "docs/filing.md", "docs/route.md", "docs/connect.md",
    "docs/journey.md", "docs/workspace.md", "LICENSE",
)
OUTPUTS = {"portable": "cibse-plugin.zip", "claude": "cibse-claude.zip",
           "codex": "cibse-codex.zip", "chatgpt": "cibse-chatgpt.zip"}


def chatgpt_manifest():
    data = json.loads((ROOT / ".codex-plugin/plugin.json").read_bytes())
    data.pop("skills")
    data["$schema"] = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    data["repository"] = "https://github.com/FilhoRicardo/cibse-chartership-companion"
    data["license"] = "MIT"
    data["extensions"] = {"com.openai": {"interface": {
        "displayName": "CIBSE Chartership Companion",
        "shortDescription": "Keep a Notion diary and review your CIBSE evidence.",
    }}}
    return data


def write(archive, name, content):
    # Keep archives independent of checkout dates, operating system and line endings.
    info = ZipInfo(name)
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    archive.writestr(info, content, compress_type=ZIP_DEFLATED)


def build(destination, host="portable"):
    if host not in OUTPUTS:
        raise ValueError(host)
    prefix = "plugins/cibse/" if host == "codex" else ""
    with ZipFile(destination, "w", compression=ZIP_DEFLATED) as archive:
        if host == "chatgpt":
            write(archive, "plugin.json", json.dumps(chatgpt_manifest(), indent=2))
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
            write(archive, ".agents/plugins/marketplace.json", json.dumps(marketplace, indent=2))
        if host != "chatgpt":
            write(archive, "README.md", (ROOT / "docs/plugin.md").read_text("utf8"))
        for target in ("codex", "claude"):
            if host in ("portable", target):
                name = f".{target}-plugin/plugin.json"
                write(archive, prefix + name, (ROOT / name).read_text("utf8"))
        for name in SHARED:
            write(archive, prefix + name, (ROOT / name).read_text("utf8"))


if __name__ == "__main__":
    for host, filename in OUTPUTS.items():
        build(ROOT / filename, host)
        print(filename)

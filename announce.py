import hashlib
import json
import re
import subprocess
from pathlib import Path

REPOS = ["cli","bo","app","front","back","core","tooling","module-roles","module-acls","module-admins","module-languages","module-countries","module-brevo","module-users","module-settings","module-mails","module-auth","module-two-factor","module-google-login","module-facebook-login","module-gdpr","module-tracking","module-documents","module-contents","module-menus"]
STATE = Path("versions.json")


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True).strip()


def stable(tags):
    valid = [tuple(map(int, tag.removeprefix("v").split("."))) for tag in tags
             if re.fullmatch(r"v?(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}", tag)]
    return ".".join(map(str, max(valid))) if valid else None


def tags(name):
    return gh("api", "--paginate", f"repos/Symsvel-Framework/symsvel-{name}/tags?per_page=100",
              "--jq", ".[].name").splitlines()


def main():
    first = not STATE.exists()
    versions = {} if first else json.loads(STATE.read_text())
    changes = []
    for name in REPOS:
        values = tags(name)
        old = versions.get(name)
        new = stable(values + ([old] if old else []))
        if new and new != old:
            versions[name] = new
            prefix = "v" if "v" + new in values else ""
            link = f"https://github.com/Symsvel-Framework/symsvel-{name}/releases/tag/{prefix}{new}"
            entry = f"- **{name}** · {old or 'nouveau'} → [{new}]({link})"
            if not first:
                releases = json.loads(gh("api", f"repos/Symsvel-Framework/symsvel-{name}/releases?per_page=30") or "[]")
                body = next((r.get("body") or "" for r in releases if r["tag_name"] == prefix + new
                             and not r["draft"] and not r["prerelease"]), "").strip()
                if body:
                    # Render upstream prose as literal text, without mentions or embedded HTML.
                    excerpt = body[:1400].replace("\r", "").replace("\t", " ")
                    entry += "\n\n" + "\n".join("      " + line for line in excerpt.splitlines()[:60]) + "\n"
            changes.append(entry)
    if not versions:
        raise RuntimeError("Empty version index")
    if not changes:
        return
    data = json.dumps(versions, indent=2, sort_keys=True) + "\n"
    if not first:
        # Same tag on retry if the index push failed after publishing.
        tag = "updates-" + hashlib.sha256(data.encode()).hexdigest()[:16]
        notes = "## Versions stables\n\n" + "\n".join(changes)
        notes += ("\n\nConsultez les liens pour les détails, ruptures, correctifs et migrations. "
                  "Vérifiez la compatibilité des dépendances en préproduction avant "
                  "d’exécuter `symsvel update` pour les paquets du projet. "
                  "La CLI se met à jour séparément.\n")
        existing = gh("release", "list", "--limit", "100", "--json", "tagName", "--jq", ".[].tagName")
        if tag not in existing.splitlines():
            gh("release", "create", tag, "--title", f"SymSvel · Versions stables ({len(changes)})", "--notes", notes)
    STATE.write_text(data)
    for args in [["add", "versions.json"], ["-c", "user.name=github-actions[bot]",
                 "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
                 "commit", "-m", "Refresh stable versions"], ["push", "origin", "HEAD:main"]]:
        subprocess.run(["git", *args], check=True)


if __name__ == "__main__":
    main()

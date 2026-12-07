"""Vérifie la structure du plugin Kinetix (lancé par la CI et en local)."""

import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PLUGIN = RACINE / "plugins" / "kinetix"
NOM = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
erreurs = []


def entete(fichier):
    """Renvoie les champs simples de l'en-tête --- ... --- d'un fichier Markdown."""
    texte = fichier.read_text(encoding="utf-8")
    if not texte.startswith("---\n"):
        erreurs.append(f"{fichier}: pas d'en-tête ---")
        return {}
    fin = texte.find("\n---", 4)
    champs = {}
    for ligne in texte[4:fin].splitlines():
        m = re.match(r"^([a-z]+):\s*(.*)$", ligne)
        if m:
            champs[m.group(1)] = m.group(2).strip()
    return champs


for chemin in [RACINE / ".claude-plugin" / "marketplace.json", PLUGIN / ".claude-plugin" / "plugin.json"]:
    try:
        json.loads(chemin.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        erreurs.append(f"{chemin}: JSON invalide ({exc})")

versions = {
    json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"],
    json.loads((RACINE / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))["plugins"][0]["version"],
}
if len(versions) != 1:
    erreurs.append(f"versions différentes entre plugin.json et marketplace.json : {versions}")

for dossier in sorted((PLUGIN / "skills").iterdir()):
    skill = dossier / "SKILL.md"
    if not skill.is_file():
        erreurs.append(f"{dossier}: SKILL.md manquant")
        continue
    champs = entete(skill)
    if champs.get("name") != dossier.name:
        erreurs.append(f"{skill}: name doit valoir {dossier.name}")
    if len(champs.get("description", "")) < 30:
        erreurs.append(f"{skill}: description trop courte")

for agent in sorted((PLUGIN / "agents").glob("*.md")):
    champs = entete(agent)
    for cle in ("name", "description", "model", "color"):
        if not champs.get(cle):
            erreurs.append(f"{agent}: champ {cle} manquant")
    if champs.get("name") != agent.stem or not NOM.match(agent.stem):
        erreurs.append(f"{agent}: name doit valoir {agent.stem} (minuscules et tirets)")

secret = re.compile(r"(BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]{20,}|PASSWORD=\S{8,})")
for fichier in RACINE.rglob("*"):
    if fichier.is_file() and ".git" not in fichier.parts and fichier.suffix in {".md", ".json", ".yml", ".yaml"}:
        if secret.search(fichier.read_text(encoding="utf-8", errors="ignore")):
            erreurs.append(f"{fichier}: ressemble à un secret, à retirer")

if erreurs:
    print("\n".join(erreurs))
    sys.exit(1)
print("Plugin valide.")

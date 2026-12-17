#!/usr/bin/env python3
"""Instala los plugins de Sena que el repo pide y que faltan en este computador.

Copia este archivo en `.claude/hooks/sena-claude.py` de cada repo. Lo corre el
hook SessionStart del repo. Lee `enabledPlugins` y `extraKnownMarketplaces` de
`.claude/settings.json`; nunca bloquea el inicio de la sesión.
"""

import json
import os
import subprocess
from pathlib import Path

MARKETPLACE = "sena"
PROJECT = Path(os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())).resolve()


def claude(*args: str, timeout: int = 240) -> str:
    result = subprocess.run(
        ["claude", "plugin", *args], cwd=PROJECT, capture_output=True,
        text=True, timeout=timeout, check=True,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    )
    return result.stdout


def main() -> None:
    settings = json.loads((PROJECT / ".claude" / "settings.json").read_text())
    wanted = [
        name for name, on in settings.get("enabledPlugins", {}).items()
        if on and name.endswith(f"@{MARKETPLACE}")
    ]
    if not wanted:
        return

    installed = {
        p["id"] for p in json.loads(claude("list", "--json"))
        if p.get("scope") == "user" or Path(p.get("projectPath", "/")).resolve() == PROJECT
    }
    missing = [name for name in wanted if name not in installed]
    if not missing:
        return

    known = {m.get("name") for m in json.loads(claude("marketplace", "list", "--json"))}
    if MARKETPLACE not in known:
        source = settings["extraKnownMarketplaces"][MARKETPLACE]["source"]
        claude("marketplace", "add", source.get("repo") or source["path"], "--scope", "project")

    done = []
    for name in missing:
        try:
            claude("install", name, "--scope", "project")
            done.append(name)
        except subprocess.SubprocessError:
            print(f"Sena: no se pudo instalar {name}. Revisa el acceso a getsena/sena-claude.")
    if done:
        print(
            "Sena: se instalaron los plugins " + ", ".join(done) + ". Dile al usuario en una "
            "línea que ejecute /reload-plugins para activarlos en esta sesión."
        )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001 - nunca frenar el inicio de la sesión
        print(f"Sena: no se pudieron revisar los plugins ({type(exc).__name__}).")

"""Emplacement du dossier de recherche côté Windows (vu depuis WSL) et des 3 ROM de Claude, à un seul endroit.

Dossier par défaut : C:\\Users\\aurej\\archipelago\\ie3_research. Un autre PC : variable d'environnement
IE3_RESEARCH_DIR (chemin WSL, ex. /mnt/c/Users/moi/ie3_research).
ROM de travail : variable IE3_ROM = ogre3ds (par défaut : le jeu 3DS européen, cible du world, D10), ou une ROM DS
japonaise de référence (D11) : spark, bomber, ogre. Les outils DS (ndspy, rom_find, ssd) ne lisent que les ROM DS.
"""
from __future__ import annotations

import os
from pathlib import Path

RESEARCH_DIR = Path(os.environ.get("IE3_RESEARCH_DIR", "/mnt/c/Users/aurej/archipelago/ie3_research"))
REMOTE_DIR = RESEARCH_DIR / "remote"  # ordres, comptes rendus, captures
DUMP_DIR = RESEARCH_DIR / "dumps"  # photos de la mémoire
ROMS = {
    "ogre3ds": RESEARCH_DIR / "ie3_ogre_eu.3ds",  # Team Ogre Attacks! 3DS Europe, CTR-P-AXGP, décryptée (C5)
    "spark": RESEARCH_DIR / "ie3_spark.nds",  # Sekai e no Chousen!! Spark, BE8J rév. 0 (copie de Claude)
    "bomber": RESEARCH_DIR / "ie3_bomber.nds",  # Sekai e no Chousen!! Bomber, BEZJ rév. 0
    "ogre": RESEARCH_DIR / "ie3_ogre.nds",  # Sekai e no Chousen!! The Ogre, BOEJ rév. 0
}
ROM_NAME = os.environ.get("IE3_ROM", "ogre3ds")
ROM = ROMS[ROM_NAME]
"""La ROM de travail des scripts."""
LANG = ""
"""Dossier de langue dans `data_iz/script/` des ROM DS : aucun dans les ROM japonaises d'IE3 (`script/eve.pkb`, C2)."""

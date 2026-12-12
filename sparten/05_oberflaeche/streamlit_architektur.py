"""Architektur-Seite fuer die spaetere saubere Streamlit-App.

Einzige Fremdabhaengigkeit ist Streamlit, und die wird erst in render()
importiert. So bleiben Quelle und Struktur ohne installiertes Streamlit
testbar. Streamlit rendert Mermaid nicht nativ; die Seite zeigt deshalb die
strukturierte Uebersicht plus die unveraenderte Mermaid-Quelle aus
docs/ARCHITEKTUR.md, statt ein externes Script zu laden.
"""
from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parents[2]
ARCHITEKTUR_MD = REPO_ROOT / "docs" / "ARCHITEKTUR.md"

SPARTEN = (
    ("02 Dokumente", ("Eingang, Hash, Metadaten, Index: dokumentiert",)),
    ("01 Kern", ("Policy-Engine: 5 Regeln, getestet",
                 "Registry: 114 Einträge, Validator",
                 "Hashkette, Cache, Parser, CALM: getestet",
                 "51 Tests grün")),
    ("03 Prüfung", ("13 Prüfrollen: Arbeitsmethode",
                    "Primärbeleg vor Behauptung")),
    ("04 Archiv", ("94 Drive-Einträge, 73 sortiert", "8 Bibliotheken")),
    ("05 Oberfläche", ("Webador live", "Vercel-Plattform live",
                       "API-Kern getestet; FastAPI-HTTP nur Syntax")),
    ("06 Ausbau - geplant, nicht integriert",
     ("Consensus, Recovery, Cluster, Vector", "Go/Rust: Experiment")),
)


def mermaid_source(path=ARCHITEKTUR_MD):
    """Mermaid-Block aus der Architektur-Doku lesen, ohne ihn zu veraendern."""
    text = Path(path).read_text(encoding="utf-8")
    match = re.search(r"```mermaid\n(.*?)```", text, re.S)
    if not match:
        raise ValueError("kein Mermaid-Block in %s" % path)
    return match.group(1).strip()


def render():
    import streamlit as st

    st.title("Architektur")
    st.caption("Thomas entscheidet · Graf von Muse bereitet vor · "
               "veröffentlicht nur mit Freigabe. Geprüfter Stand 2026-12-12.")
    cols = st.columns(len(SPARTEN))
    for col, (title, items) in zip(cols, SPARTEN):
        with col:
            st.subheader(title)
            for item in items:
                st.write(item)
    st.subheader("Mermaid-Quelle")
    st.code(mermaid_source(), language="mermaid")


if __name__ == "__main__":
    render()

"""b6_sys-komponents: saubere Streamlit-App.

Start: streamlit run streamlit_app.py
Einzige externe Abhaengigkeit: Streamlit (requirements.txt). Alle Daten
kommen aus diesem Repository, alle Funktionen laufen lokal in der Sitzung.
Kein Netzwerk, kein externer Chat, kein Alt-HTML, keine Mock-Erfolge.
"""
import importlib.util
import json
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent


def _load_logik():
    name = "b6_app_logik"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(
            name, ROOT / "sparten" / "05_oberflaeche" / "app_logik.py")
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


L = _load_logik()

st.set_page_config(page_title="b6_sys-komponents", layout="wide")

# Statisches Black-Metallic-CSS, keine Nutzerdaten darin.
st.markdown(
    """
    <style>
    .stApp { background: linear-gradient(160deg, #050506 0%, #14161a 55%, #1d2026 100%); }
    h1 { font-size: 3.4rem !important; letter-spacing: .02em; color: #f4f5f7 !important; }
    h2, h3 { color: #e8eaee !important; }
    [data-testid="stMetric"] {
        background: linear-gradient(150deg, #1a1d22, #101215);
        border: 1px solid #4a4f59; border-radius: 14px; padding: 1.1rem 1.2rem;
    }
    [data-testid="stMetricValue"] { font-size: 2.6rem; color: #ffffff; }
    [data-testid="stMetricLabel"] { color: #c9ccd4; }
    section[data-testid="stSidebar"] { background: #0a0b0d; border-right: 1px solid #3a3e47; }
    .block-container { padding-top: 2.2rem; max-width: 1500px; }
    hr { border-color: #4a4f59; }
    </style>
    """,
    unsafe_allow_html=True,
)

registry = L.load_registry()
entries = registry["entries"]
counts = L.registry_counts(entries)

st.title("b6_sys-komponents")
st.caption("Black Six Strategie · Deca Omni-Consultant Mensch+KI · "
           "nur was real ist · geprüfter Stand 2026-12-12")

page = st.sidebar.radio(
    "Bereich",
    ["Übersicht", "Registry", "Architektur", "Policy-Check",
     "Hash-Werkzeuge", "CALM-Prüfung"],
)
st.sidebar.caption("Alles lokal aus diesem Repository. Kein Netzwerk, "
                   "keine Falldaten, keine Secrets.")


def uebersicht():
    st.header("Übersicht")
    cols = st.columns(4)
    cols[0].metric("Registry-Einträge", counts["gesamt"])
    cols[1].metric("Dokumentiert", counts["status"].get("dokumentiert", 0))
    cols[2].metric("Geplant", counts["status"].get("geplant", 0))
    cols[3].metric("Mit Code-Beleg", counts["mit_beleg"])
    st.caption("0 Einträge sind als real gezählt, solange kein Eintrag eindeutig "
               "an getesteten Code gebunden ist. Zahlen direkt aus "
               "registry/clean_registry.json gezählt.")
    st.divider()
    cols = st.columns(3)
    for i, (label, value) in enumerate(L.BELEGTE_ZAHLEN):
        cols[i % 3].metric(label, value)
    st.divider()
    st.subheader("Komponenten-Status")
    st.dataframe([{"Komponente": a, "Status": b} for a, b in L.STATUS],
                 hide_index=True)
    st.caption("Keine Zertifizierung, kein WORM-, Kernel- oder "
               "Post-Quantum-Laufzeitanspruch ohne Nachweis in Code und Tests. "
               "Keine Rechtsberatung, keine Vertretung.")


def registry_seite():
    st.header("Registry")
    st.caption("Bereinigte Registry: Notebook-Einträge sind benannte "
               "Registry-Einträge, keine physischen Knoten.")
    search = st.text_input("Suche in ID, Name, Bereich")
    cols = st.columns(4)
    types = cols[0].multiselect("Typ", sorted({e["type"] for e in entries}))
    statuses = cols[1].multiselect("Status", sorted({e["status"] for e in entries}))
    rings = cols[2].multiselect("Ring", sorted({e["ring"] for e in entries}))
    sources = cols[3].multiselect("Quelle", sorted({e["source"] for e in entries}))
    found = L.filter_entries(entries, search, types, statuses, rings, sources)
    st.metric("Treffer", len(found))
    st.dataframe(found, hide_index=True)
    cap = registry.get("capacity_note") or {}
    if cap:
        st.caption(f"{cap.get('pending_slots', 0)} leere Pending-Slots nur als "
                   f"Kapazitätsnotiz, fehlende IDs: {', '.join(cap.get('missing_ids', []))}.")


def architektur_seite():
    st.header("Architektur")
    st.caption("Thomas entscheidet · Maschine bereitet vor · "
               "veröffentlicht nur mit Freigabe. Geplantes sichtbar getrennt.")
    for title, items in L.architektur.SPARTEN:
        st.subheader(title)
        for item in items:
            st.write("- " + item)
    st.subheader("Mermaid-Quelle")
    st.caption("Streamlit rendert Mermaid nicht nativ; kein externes Script, "
               "deshalb die unveränderte Quelle aus docs/ARCHITEKTUR.md.")
    st.code(L.architektur.mermaid_source(), language="mermaid")


def policy_seite():
    st.header("Policy-Check")
    st.caption("Echte Engine aus core/runtime-governance: exakte Aktionsnamen, "
               "deny vor review vor allow, unbekannt geht in review. "
               "Sie scannt keine Inhalte und erkennt keine Secrets selbst.")
    st.dataframe(L.policy_rules(), hide_index=True)
    choice = st.selectbox("Bekannte Aktion", L.policy_actions() + ["Eigene Aktion …"])
    action = st.text_input("Aktionsname") if choice == "Eigene Aktion …" else choice
    if st.button("Prüfen") and action.strip():
        result = L.policy_check(action.strip())
        st.metric("Ergebnis", result["outcome"])
        st.json(result)


def hash_seite():
    st.header("Hash-Werkzeuge")
    st.caption("Lokal in dieser Sitzung. Hashes sind keine Signatur und kein "
               "Identitätsnachweis; die Kette macht Änderungen erkennbar, "
               "verhindert sie nicht. Kein WORM. Nach Sitzungsende ist sie weg, "
               "außer du exportierst sie.")
    text = st.text_area("Text", height=160)
    if st.button("Hashes berechnen"):
        try:
            st.json(L.hash_text(text))
        except ValueError as exc:
            st.error(str(exc))
    upload = st.file_uploader("Oder Datei hashen (wird nicht gespeichert)")
    if upload is not None:
        st.json(L.hash_bytes(upload.getvalue()))

    st.divider()
    st.subheader("Sitzungs-Hashkette")
    records = st.session_state.setdefault("chain", [])
    label = st.text_input("Bezeichnung des Eintrags")
    if st.button("Text oben als Hash anhängen"):
        try:
            L.chain_append(records, label, text)
            st.success("Angehängt. Gespeichert ist nur der Hash, nicht der Text.")
        except ValueError as exc:
            st.error(str(exc))
    cols = st.columns(2)
    cols[0].metric("Einträge", len(records))
    cols[1].metric("Kette gültig", "ja" if L.chain_verify(records) else "NEIN")
    if records:
        st.dataframe(records, hide_index=True)
        st.download_button("Kette als JSON exportieren",
                           json.dumps(records, ensure_ascii=False, indent=2),
                           file_name="b6_hashkette.json", mime="application/json")


def calm_seite():
    st.header("CALM-Prüfung")
    st.caption("Identifier-Validator aus sparten/03_pruefung: B6_-Präfix, "
               "UPPER_SNAKE_CASE, verbotene Zeichenklassen. "
               "Kein Zertifizierungsnachweis.")
    identifier = st.text_input("Identifier", placeholder="B6_SYS_CORE_ENGINE")
    if st.button("Prüfen") and identifier.strip():
        result = L.calm_check(identifier)
        st.metric("Gültig", "ja" if result["valid"] else "NEIN")
        for violation in result["violations"]:
            st.write("- " + violation)


{"Übersicht": uebersicht, "Registry": registry_seite,
 "Architektur": architektur_seite, "Policy-Check": policy_seite,
 "Hash-Werkzeuge": hash_seite, "CALM-Prüfung": calm_seite}[page]()

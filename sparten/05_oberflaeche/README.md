# 05 Oberfläche

Website, Dashboards, System Map.

| Teil | Status |
|---|---|
| Neue Streamlit-App (`streamlit_app.py` im Root, Logik `app_logik.py`) | real lokal, getestet, nicht deployt |
| Architektur-Seite (`streamlit_architektur.py`) | real, Teil der neuen App |
| Altes Streamlit-Cockpit (app.py, 2.027 Zeilen) | Quelle in `b6_sys-cockpit-quelle`, Monolith mit Mock-Fallbacks, nicht übernommen |
| b6_sys Audit App | real lokal, nicht veröffentlicht |
| Webador-Seite b6_sys-komponents | live, außerhalb dieses Repos |
| Ältere HTML-Seiten | `b6_sys-archiv-ultimate` und `b6_sys-archiv-core`, nur als Quelle |

Start lokal: `pip install -r requirements.txt`, dann `streamlit run streamlit_app.py` im Repository-Root. Für Streamlit Cloud fehlt die Bindung in den App-Einstellungen (Repository, Branch, Startdatei); die alte App bleibt unangetastet, bis das entschieden ist.

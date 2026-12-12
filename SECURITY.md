# Sicherheit

## Regeln

- Keine Passwörter, API-Schlüssel, Tokens oder privaten Schlüssel im Repository — auch nicht in READMEs, Beispielen oder Screenshots.
- Schlüssel nur als Umgebungsvariablen oder über den Secret-Store der jeweiligen Plattform.
- Keine Fallakten, Gesundheitsdaten, Daten Minderjähriger oder privaten Links.
- Datenbanken, Exporte und Logs bleiben lokal (siehe .gitignore).

## Wenn ein Schlüssel öffentlich wurde

1. Schlüssel beim Anbieter sofort widerrufen und ersetzen. Löschen aus der Datei reicht nicht, die Git-Historie bleibt.
2. Prüfen, wo der alte Schlüssel sonst benutzt wurde.
3. Erst danach die Datei bereinigen.

## Melden

Sicherheitsprobleme bitte nicht als öffentliches Issue mit Details, sondern per E-Mail:
info@koenigkoeniglegaltechnologieblacksixstrategiedecaomni-co.com

Bitte keine echten Schlüssel oder sensiblen Unterlagen mitsenden — Pfad und Beschreibung genügen.

## Status

Dieses Repository behauptet keine Zertifizierung und keine geprüfte Laufzeitsicherheit. Was getestet ist, steht bei der jeweiligen Komponente; der Rest ist dokumentiert oder geplant.

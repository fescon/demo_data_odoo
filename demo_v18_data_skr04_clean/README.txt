Demo module: demo_v18_data_skr04_clean

Dieses Modul erzeugt Demo-Daten für Odoo 18 mit installierter deutscher Lokalisierung (l10n_de, SKR04).

Inhalt:
- 15 deutsche Unternehmen
- 10 EU-Unternehmen
- 500 Eingangsrechnungen (in_invoice)
- 500 Ausgangsrechnungen (out_invoice)
- 20 Anlagenbuchungen (account.asset)

Besonderheiten:
- Kontenverweise nutzen SKR04-Codes (1200 Forderungen, 1600 Verbindlichkeiten, 8400 Erlöse 19%, 6000 Aufwand, 0200 Anlagevermögen, 0300 kum. Abschreibung, 7000 Abschreibungsaufwand).
- Steuern nutzen die in l10n_de enthaltenen Tax-IDs (z. B. l10n_de.vat19).
- Journale werden nicht angelegt, sondern bestehende Standardjournale verwendet.

Installation:
1) Ordner in den Addons-Pfad kopieren.
2) Apps-Liste aktualisieren.
3) Modul "Demo Data v18 (SKR04, l10n_de)" installieren.

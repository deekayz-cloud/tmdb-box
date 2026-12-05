# TMDB Backgrounds für die Mi Box (CleanYourTV)

Ableger von `deekayz-cloud/tmdb` (das Original bleibt unverändert und läuft weiter für den FireTV).

Unterschiede zum Original:

- Nur die Color-Variante.
- Logo, Metadaten und Beschreibung sitzen `TEXT_SHIFT` px tiefer (Standard 280 auf der 4K-Fläche),
  damit sie unter der Uhr des CleanYourTV-Launchers liegen. Das Motiv beginnt weiterhin ganz oben.
- Bilder werden als 1920x1080-JPEG gespeichert (die Box zeigt 1080p).
- Ein Manifest: `https://deekayz-cloud.github.io/tmdb-box/tmdb_box.json` (`title`, `location`, `url_img`).

## Setup

1. `gh secret set TMDB_BEARER_TOKEN --repo deekayz-cloud/tmdb-box`
2. Settings → Pages → Source: "GitHub Actions"
3. `gh workflow run generate.yml --repo deekayz-cloud/tmdb-box`

Läuft alle 6 Stunden (um :30, versetzt zum Original).

Manuell starten: `gh workflow run generate.yml --repo deekayz-cloud/tmdb-box`

# Pink Iron

A pink, installable workout tracker web app: log machine and dumbbell exercises with reps and weight, browse and compare workout days, and watch progress charts.

- **Install on iPhone:** open the app in Safari → Share → Add to Home Screen.
- **Storage:** everything is saved on-device (localStorage) and optionally backed up to a single `pinkiron-data.json` file in your Google Drive (`drive.file` scope — the app can only see that one file).
- **Offline:** a service worker caches the app shell, so it opens without a connection.

No build step — plain HTML/CSS/JS, hosted on GitHub Pages.

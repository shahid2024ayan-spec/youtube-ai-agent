# Connect directly to YouTube

vidIQ connection and this project's official YouTube API connection are separate. This program never asks for your Google password.

1. Open https://console.cloud.google.com/ and sign in with the Google account that owns the channel.
2. Create a Google Cloud project.
3. In APIs & Services → Library, enable **YouTube Data API v3**.
4. Configure the OAuth consent screen and add your Google account as a test user while the app is in testing.
5. Create an OAuth Client ID with application type **Desktop app**.
6. Download its JSON file into the project folder as `client_secret.json`. Never commit it.
7. Run `python main.py --connect-youtube`.
8. The terminal prints a Google authorization URL. Open it in the phone browser, approve the permissions and finish the localhost redirect. The program saves `token.json` locally and displays the channel it connected to.
9. Test a private upload: `python main.py --topic "test upload" --render --publish --privacy private`.

Review the private upload in YouTube Studio. Use `--privacy public` only when you explicitly want immediate public publishing. A scheduled upload must be private and use a future timezone-aware time.

## Optional GitHub Actions

To run in GitHub Actions, add repository Actions secrets yourself:
- `YOUTUBE_CLIENT_SECRET_JSON`: full contents of client_secret.json
- `YOUTUBE_TOKEN_JSON`: full contents of token.json

The workflow is manual by default and uploads privately only if you manually choose its publish input and add the repository variable `AUTO_PUBLISH=true`. OAuth test-mode refresh tokens may expire after seven days. Google may require additional consent-screen verification for production use. Never paste these files or their contents into chat.

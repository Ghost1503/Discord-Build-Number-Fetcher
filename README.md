# Discord Build Number Fetcher

A lightweight Python tool that fetches the **latest Discord web client build number** directly from Discord's login page. Useful for automation, API clients, or keeping your Discord-related projects in sync with the current web build.

## Features

- **Fetches the latest build number** — Gets the current Discord web build number from live assets
- **No API keys required** — Uses Discord's public login page and JS assets
- **TLS-friendly** — Uses `tls_client` for reliable requests that match browser fingerprints
- **Simple API** — One class, one method; drop into your project or run as a script
- **Colored logging** — Clear success/error output via the bundled logger

## Requirements

- Python 3.7+
- [tls_client](https://github.com/FlorianREGAZ/Python-Tls-Client) — TLS session that mimics browser requests
- [colorama](https://pypi.org/project/colorama/) — Colored terminal output (for logger)

## Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/YOUR_USERNAME/discord-build-number-fetcher.git
cd discord-build-number-fetcher
pip install tls_client colorama
```

Or add to your project and install:

```bash
pip install tls_client colorama
```

## Usage

### Run as a script

Print the latest build number to the console:

```bash
python main.py
```

### Use in your code

```python
from main import Build_number

fetcher = Build_number()
build_number = fetcher.get_build_number()

if build_number:
    print(f"Discord build number: {build_number}")
    # Use build_number in x-super-properties (see below)
else:
    print("Failed to fetch build number")
```

## Where the build number is used

The fetched build number is meant for the **`x-super-properties`** header used in Discord's API requests. That header is **Base64 encoded**. When you decode it, the payload is a JSON object that includes a field named **`client_build_number`** — that's where you put the latest build number from this fetcher.

**Flow:**

1. Fetch the latest build number with this tool.
2. Build your super-properties JSON (with `client_build_number` and any other fields Discord expects).
3. Base64-encode that JSON and set it as the `x-super-properties` header.

Example (conceptually):

```python
import base64
import json

# After fetching build_number with this tool:
payload = {
    "client_build_number": build_number,  # ← use the fetched value here
    # ... other super-properties fields (os, browser, etc.)
}
header_value = base64.b64encode(json.dumps(payload).encode()).decode()
# Use header_value in your request: headers["x-super-properties"] = header_value
```

Keeping `client_build_number` up to date (via this fetcher) helps your requests match the current Discord web client and can reduce issues with outdated or invalid super-properties.

## How it works

1. **Request the login page** — `https://discord.com/login` is fetched with browser-like headers.
2. **Extract script sources** — Script tags are parsed to get the URLs of Discord’s main JS assets.
3. **Search assets for the build** — Each `.js` asset is fetched and scanned for the build number using regex patterns that match Discord’s minified code (e.g. `YA("buildNumber","123456")` or `buildNumber:"123456"`).
4. **Return the first match** — The first build number found is returned; this corresponds to the current web client build.

The result is the same build number the Discord web app uses, so you can plug it into `client_build_number` inside the Base64-encoded `x-super-properties` header.

## Project structure

```
discord-build-number-fetcher/
├── main.py      # Build_number class and script entry point
├── logger.py    # Colored logging helpers
└── README.md    # This file
```

## Credits & Contact

If this project helped you, consider giving it a **star** on GitHub.

- **Discord server:** [discord.gg/razor-cap](https://discord.gg/razor-cap)
- **Discord:** **@ghost.alt.v2**

## License

Use and modify as you like. Consider adding a license file (e.g. MIT) if you publish the repo.

---

**Note:** This project is not affiliated with Discord. It only reads public web assets. Use responsibly and in line with Discord’s Terms of Service.

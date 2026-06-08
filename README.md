# Muse - ADB Music Automation CLI

**Muse** is a professional Python-based command-line interface (CLI) designed for seamless Android music automation and library management. It bridges the gap between your Android device, cloud-stored music data, and local processing tools.

By leveraging **ADB (Android Debug Bridge)** and **yt-dlp**, Muse allows users to synchronize music libraries, download tracks from YouTube, manage recommendations based on listening history, and automate device interactions without a graphical interface.

## Overview

Muse is engineered for users who prefer terminal-centric workflows for managing their music ecosystem. It provides direct control over Android devices via ADB, handles complex Google Takeout imports for library migration, and provides a structured way to maintain a high-quality local music collection (`./musics`).

Key focus areas:
- **Android Integration:** Direct file synchronization and authentication over ADB.
- **Automation:** Scriptable CLI commands for repetitive tasks like syncing and downloading.
- **Data-Driven:** Recommendation engine powered by music metadata and analytics.
- **Cloud Connectivity:** Integration with Google Drive for Takeout data retrieval.

---

## Features

- **ADB Device Control:** Authenticate and communicate with Android devices over USB or Wi-Fi (ADB over TCP/IP).
- **Automated Music Sync:** Synchronize local music files directly to your Android device's storage.
- **YouTube Integration:** Download high-quality audio tracks using `yt-dlp` by providing music IDs.
- **Google Takeout Support:** Automatically download and unzip Google Drive takeout files for library analysis.
- **Music Analytics ("Wrapped"):** Parse listening history and music metadata (CSV-based) to generate insights.
- **Recommendation System:** Generate and manage music recommendations, with support for batch downloading recommended tracks.
- **Library Management:** Structured storage and tracking of music files in the `./musics` directory.

---

## Requirements

- **Python:** 3.8 or higher.
- **Operating System:** Windows (bundled with `adb.exe`), or Linux/macOS with system-wide ADB.
- **Platform Tools:** ADB binaries (included in `./platform-tools`).
- **Android Device:** USB Debugging enabled (and Wireless Debugging for Wi-Fi auth).
- **Dependencies:** Listed in `requirements.txt` (includes `yt-dlp`, `google-api-python-client`, etc.).

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-repo/muse.git
   cd muse
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   pyinstaller muse.spec
   ```

3. **Setup ADB:**
   The tool uses the bundled `platform-tools/adb.exe` on Windows.

4. **Google Drive Integration (Optional):**
   Place your `client_secret.json` in the root directory and ensure `tokens/` directory is writable for Google Drive authentication.

---

## Usage

The tool is invoked via `main.py` using a subcommand-based structure.

```bash
muse <command> [action] [options]
```

### Basic Commands
- `auth`: Perform ADB Wi-Fi authentication.
- `download`: Download specific tracks from YouTube.
- `sync`: Synchronize local library to your phone.
- `recommendation`: Manage and download recommended music.

---

## Command Structure

Muse uses a modular controller-parser architecture:
- `command/parser/`: Defines the CLI argument structure using `argparse`.
- `command/controllers/`: Contains the logic execution for each command.

### 1. Auth
Connect to a device via IP and Port for wireless ADB.
```bash
muse auth 192.168.1.28:38113
```

### 2. Download
Download a track by its YouTube ID.
```bash
muse download <music_id>
```

### 3. Sync
Sync downloaded music files to the device's `/sdcard/Music` (default).
```bash
muse sync --path /sdcard/Music/MyPlaylist
```

### 4. Recommendation
Manage your music discovery workflow.
```bash
# Download tracks based on your recommendation list
muse recommendation download

# Fetch/Upload latest recommendation data from Takeout
muse recommendation upload
```

---

## Examples

### Connect Android device via ADB Wi-Fi
Enable wireless debugging on your phone, note the IP and port, and run:
```bash
muse auth 192.168.0.15:45678
```

### Synchronize library
After downloading new tracks, push them to your device:
```bash
muse sync
```

### Analyze Listening History (Wrapped)
The recommendation engine uses `src/wrapped` to parse `music library songs.csv` and identify your most-played tracks to suggest new downloads.

---

## How It Works

1. **Argparse Routing:** `Parser` class in `command/parser/` configures subparsers for each command.
2. **Controller Execution:** `CMD` router matches the command to a `Controller` (e.g., `Sync()`), which executes the business logic.
3. **ADB Layer:** `src/adb/` provides a Pythonic wrapper around shell commands sent to `platform-tools/adb.exe`.
4. **Data Modeling:** `src/models/` ensures consistent data structures for music tracks and metadata across the app.

---

## Project Modules

- **adb module:** Handles low-level device communication and shell execution.
- **yt-dlp wrapper:** Manages high-quality audio extraction from YouTube.
- **takeout integration:** Handles Google Drive API calls to find and download Takeout archives.
- **wrapped analytics:** Processes CSV data from Google Takeout to generate listening stats.
- **directory_reader:** Utility for scanning and managing the local `./musics` repository.

---

## Troubleshooting

- **ADB device not found:** Ensure USB Debugging is on. Run `adb kill-server` followed by `adb devices`.
- **Unauthorized device:** Check your phone screen for the RSA key fingerprint prompt.
- **Missing platform-tools:** Ensure the `./platform-tools` folder contains `adb.exe`.
- **Google Auth issues:** Delete the contents of `./tokens/` and re-run `auth` or `recommendation upload` to refresh the OAuth flow.

---

## Roadmap

- Support for multiple Android devices simultaneously.
- Enhanced metadata tagging (ID3 tags) after download.
- Support for Spotify/Apple Music history import.
- Cross-platform ADB path detection (Linux/macOS).

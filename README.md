# 🎬 Lyrics Agent

Generate **TikTok-ready karaoke lyric videos** in one command.

Paste an Apple Music link (or type a song + artist), and the tool will:

1. Fetch timestamped lyrics from [LRCLib](https://lrclib.net)
2. Generate a looping **Studio Ghibli-style AI video clip** via [Higgsfield](https://cloud.higgsfield.ai)
3. Burn the lyrics onto the clip with precise timing using **ffmpeg + Pillow**
4. Save a 9:16 MP4 ready to upload to TikTok (add the song there after uploading)

---

## ✨ Example

```bash
python main.py "https://music.apple.com/us/album/espresso/1739656661?i=1739657358"
```

```
Identified: 'Espresso' by Sabrina Carpenter
[1/4] Fetching synced lyrics for 'Espresso' by Sabrina Carpenter...
[2/4] Parsing LRC timestamps...
      32 lines, 44.3s total
[3/4] Generating AI video clip via Higgsfield...
      Prompt #7: Studio Ghibli animation style, 2D anime aesthetic...
      Waiting for Higgsfield to generate your clip...
      Generating...
      Raw clip saved to: output/raw_clip_20250522_143201.mp4
[4/4] Compositing lyrics onto video...

Done! Video saved to: output/espresso_sabrina_carpenter_20250522_143418.mp4
Note: Video is silent — add music in TikTok's editor after uploading.
```

---

## 🛠 Prerequisites

| Requirement | Version | Install |
|---|---|---|
| Python | 3.9+ | [python.org](https://www.python.org/downloads/) |
| ffmpeg | any | `brew install ffmpeg` / `sudo apt install ffmpeg` |
| Higgsfield account | — | [cloud.higgsfield.ai](https://cloud.higgsfield.ai) |

> **ffmpeg** must be on your `PATH`. Verify with `ffmpeg -version`.

---

## 🚀 Quick Start

### 1 — Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/lyrics-agent.git
cd lyrics-agent
```

### 2 — Create a virtual environment (recommended)

```bash
python -m venv .venv
source .venv/bin/activate      # macOS / Linux
# .venv\Scripts\activate       # Windows
```

### 3 — Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4 — Add your Higgsfield credentials

Copy the example env file and fill in your keys:

```bash
cp .env.example .env
```

Open `.env` and edit it:

```dotenv
# Option A — single combined key (format: apikey:apisecret)
HF_KEY=your-api-key:your-api-secret

# Option B — separate key and secret
# HF_API_KEY=your-api-key-here
# HF_API_SECRET=your-api-secret-here
```

**Where to find your Higgsfield credentials:**

1. Log in at [cloud.higgsfield.ai](https://cloud.higgsfield.ai)
2. Go to **Settings → API Keys**
3. Copy your API Key and API Secret

> **Note:** Generating one video clip costs credits on your Higgsfield plan. The default model (`bytedance/seedance-2.0/text-to-video`) uses approximately 4–8 credits per clip. Check `config.py` to change the model.

---

## 📖 Usage

### Using an Apple Music link (easiest)

```bash
python main.py "https://music.apple.com/us/album/SONG_NAME/ALBUM_ID?i=TRACK_ID"
```

Just open a song in Apple Music, click **Share → Copy Link**, and paste it in.

### Using song + artist flags

```bash
python main.py --song "Blinding Lights" --artist "The Weeknd"
```

### Reuse an existing clip (skip AI generation)

If you already have a raw clip and want to re-composite the lyrics (saves credits):

```bash
python main.py --song "Levitating" --artist "Dua Lipa" \
    --skip-generate --raw-clip output/raw_clip_20250522_143201.mp4
```

---

## ⚙️ All Options

| Flag | Default | Description |
|---|---|---|
| `url` | — | Apple Music song link (positional argument) |
| `--song` | — | Song title (use with `--artist`) |
| `--artist` | — | Artist name (use with `--song`) |
| `--duration` | `45` | Cap lyrics at N seconds |
| `--clip-duration` | `5` | AI clip length: `5` or `10` seconds |
| `--prompt-index` | random | Force a specific Ghibli scene (0–11) |
| `--skip-generate` | off | Skip Higgsfield; reuse an existing raw clip |
| `--raw-clip` | — | Path to existing raw clip (required with `--skip-generate`) |

---

## 🎨 Prompt Styles

The AI clip uses a randomly selected Studio Ghibli-style scene prompt. There are 12 built-in scenes across 4 categories:

| # | Category | Scene |
|---|---|---|
| 0–2 | Wind & Fields | Hilltop, firefly path, sunlit cycling road |
| 3–6 | Sky & Water | Coastal cliff, mountain lake rain, cherry blossoms, bioluminescent sea |
| 7–8 | Town & Architecture | Rain-slicked village street, rooftop golden hour |
| 9–11 | Cozy & Intimate | Attic bedroom, morning kitchen, floating island |

Force a specific scene with `--prompt-index 4`, or add your own in `video/prompts.py`.

---

## 📁 Project Structure

```
lyrics-agent/
├── main.py                 # Entry point — wires all steps together
├── config.py               # Env vars, paths, video dimensions
├── requirements.txt        # pip dependencies
├── .env.example            # API key template
├── fonts/
│   └── BebasNeue-Regular.ttf
├── lyrics/
│   ├── apple_music.py      # Resolve Apple Music URL → song + artist
│   ├── fetcher.py          # Fetch synced LRC from LRCLib API
│   └── parser.py           # Parse LRC timestamps → LyricLine objects
└── video/
    ├── generator.py        # Submit to Higgsfield, poll, download clip
    ├── editor.py           # Loop clip + burn lyrics overlay (ffmpeg + Pillow)
    └── prompts.py          # 12 Studio Ghibli scene prompts
```

Output videos are saved to `output/` (created automatically, gitignored).

---

## 🔧 Configuration

All tuneable constants live in `config.py`:

| Constant | Default | Description |
|---|---|---|
| `HIGGSFIELD_MODEL` | `bytedance/seedance-2.0/text-to-video` | AI model used |
| `VIDEO_WIDTH / HEIGHT` | `1080 × 1920` | Output dimensions (TikTok 9:16) |
| `POLL_INTERVAL_SECONDS` | `3` | How often to check generation status |
| `MAX_POLL_SECONDS` | `300` | Timeout for generation (5 min) |

Text style is set at the top of `video/editor.py`:

| Constant | Default | Description |
|---|---|---|
| `_STROKE_WIDTH` | `3` | Outline thickness in pixels |
| `_TEXT_CENTER_Y` | `62% of height` | Vertical position of lyrics |
| `font_size` (arg) | `80` | Font size passed to `overlay_lyrics()` |

---

## ❓ Troubleshooting

### "Higgsfield credentials not set"
Make sure `.env` exists in the project root and has at least one of the credential formats from `.env.example`.

### Higgsfield returns a 500 error
The Higgsfield SDK occasionally returns server errors. Use `--skip-generate` with a previously downloaded clip to re-composite lyrics without burning more credits.

### "No synced lyrics found"
LRCLib doesn't have every song. Try slightly different title/artist spelling, or check [lrclib.net](https://lrclib.net) directly to confirm the track exists.

### "ffmpeg not found"
```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt update && sudo apt install ffmpeg
```

### Font looks wrong on Linux
The tool defaults to **LiberationSans Bold** on Linux. Install it if missing:
```bash
sudo apt install fonts-liberation
```
Or point `FONT_PATH` in `config.py` to any `.ttf` you prefer.

---

## 📦 Dependencies

All pip packages are in `requirements.txt`. Key ones:

| Package | Purpose |
|---|---|
| `higgsfield-client` | Higgsfield AI video generation |
| `Pillow` | Render lyric PNGs with word-wrap + stroke |
| `requests` | iTunes lookup, LRCLib API, clip download |
| `python-dotenv` | Load `.env` credentials |

**System dependency:** `ffmpeg` (not installable via pip).

---

## 📝 License

MIT — see [LICENSE](LICENSE).

---

## 🤝 Contributing

Pull requests welcome! Ideas for contribution:

- Additional prompt packs (e.g. cyberpunk, watercolor botanical)
- Support for Spotify links
- GUI / web interface
- Auto-upload to TikTok via their API

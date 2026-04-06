# ytmusic-mcp

Full YouTube Music control from Claude Code. Search tracks, manage playlists, bulk add/remove songs, reorder — all through natural language.

Built with [`ytmusicapi`](https://github.com/sigma67/ytmusicapi) + [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk).

> *"Add Nils Frahm and Bonobo to my deep focus playlist"* — and it just works.

---

## Why

YouTube Music has no public API. This MCP server wraps the unofficial `ytmusicapi` library to give AI assistants full playlist management capabilities. No API key needed — authenticates with your browser session.

---

## Tools

### Search
| Tool | Description |
|------|-------------|
| `search_tracks` | Search songs by name, artist, album |
| `search_videos` | Search videos — remixes, live versions, uploads |

### Playlists
| Tool | Description |
|------|-------------|
| `get_playlist` | Get all tracks from a playlist |
| `get_my_playlists` | List your library playlists |
| `create_playlist` | Create a new playlist (public/private/unlisted) |
| `edit_playlist` | Update title, description, privacy |
| `delete_playlist` | Delete a playlist |

### Tracks
| Tool | Description |
|------|-------------|
| `add_tracks` | Add tracks to a playlist by video ID |
| `remove_tracks` | Remove tracks by video ID |
| `remove_tracks_by_title` | Remove tracks by title (fuzzy match) |
| `search_and_add` | Search + add multiple tracks in one shot |
| `move_track` | Move a track to a specific position |

---

## Quick Start

### 1. Install

```bash
pip install ytmusicapi mcp
```

Requires Python 3.10+.

### 2. Authenticate

```bash
python setup_auth.py
```

Or the fast way — copy headers directly from your browser:

1. Open [music.youtube.com](https://music.youtube.com) in Chrome (logged in)
2. Open DevTools (`F12`) > **Network** tab, filter `Fetch/XHR`
3. Click any request to `music.youtube.com`
4. Right-click the request > **Copy** > **Copy as cURL (bash)**
5. Extract the headers into `browser.json` (see format below)

Credentials last ~2 years.

<details>
<summary><code>browser.json</code> format</summary>

```json
{
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.9",
    "authorization": "SAPISIDHASH ...",
    "content-type": "application/json",
    "cookie": "SOCS=...; VISITOR_INFO1_LIVE=...; LOGIN_INFO=...; SID=...; ...",
    "origin": "https://music.youtube.com",
    "referer": "https://music.youtube.com/",
    "user-agent": "Mozilla/5.0 ...",
    "x-goog-authuser": "0",
    "x-goog-visitor-id": "...",
    "x-origin": "https://music.youtube.com"
}
```

</details>

### 3. Configure Claude Code

Add to `~/.claude.json`:

```json
{
  "mcpServers": {
    "ytmusic": {
      "command": "python",
      "args": ["/absolute/path/to/ytmusic-mcp/server.py"]
    }
  }
}
```

Restart Claude Code. The 12 tools appear automatically.

---

## Usage

Once connected, talk to Claude naturally:

```
"Search for Bonobo Kerala on YouTube Music"
"Show me all my playlists"
"Add these 10 tracks to my coding playlist"
"Remove all tracks by Drake from playlist PLxx..."
"Create a new playlist called Late Night Drives"
"Move Nujabes Feather to position 1"
```

### Bulk operations

The `search_and_add` tool accepts multiple queries at once:

```
"Add these to my playlist: Tycho Awake, Nils Frahm Says, 
 Max Richter On the Nature of Daylight, Bonobo Kerala"
```

The `remove_tracks_by_title` tool uses fuzzy matching — no need for exact titles:

```
"Remove anything by 50 Cent or Mos Def from the playlist"
```

---

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `YTMUSIC_AUTH_PATH` | `./browser.json` | Path to authentication file |

---

## Security

- `browser.json` contains your YouTube session cookies — **never commit it**
- `.gitignore` excludes auth files by default
- All requests go directly to YouTube Music — no intermediary servers
- No telemetry, no data collection

---

## Compatibility

- Python 3.10+
- Claude Code (CLI, Desktop, Web)
- Works on macOS, Windows, Linux

---

## License

MIT

---

Built by [Cleanlystudio](https://cleanlystudio.com)

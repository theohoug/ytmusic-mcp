# YouTube Music MCP Server

A Model Context Protocol (MCP) server that lets AI assistants manage your YouTube Music playlists — search tracks, add/remove songs, create playlists, reorder tracks, and more.

Built with [`ytmusicapi`](https://github.com/sigma67/ytmusicapi) + [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk).

## Features

| Tool | Description |
|------|-------------|
| `search_tracks` | Search songs on YouTube Music |
| `search_videos` | Search videos (remixes, live versions) |
| `get_playlist` | Get all tracks from a playlist |
| `get_my_playlists` | List your library playlists |
| `create_playlist` | Create a new playlist |
| `edit_playlist` | Edit playlist title, description, privacy |
| `delete_playlist` | Delete a playlist |
| `add_tracks` | Add tracks by video ID |
| `remove_tracks` | Remove tracks by video ID |
| `remove_tracks_by_title` | Remove tracks by title (fuzzy match) |
| `search_and_add` | Search + add multiple tracks in one shot |
| `move_track` | Move a track to a specific position |

## Setup

### 1. Install dependencies

```bash
pip install ytmusicapi mcp
```

### 2. Authenticate with YouTube Music

```bash
python setup_auth.py
```

This will ask you to paste request headers from your browser:

1. Open [music.youtube.com](https://music.youtube.com) in Chrome (logged in)
2. Open DevTools (`F12`) → **Network** tab
3. Filter by `/browse`
4. Click any request → **Headers** → copy all **Request Headers**
5. Paste into the script

This creates a `browser.json` file (git-ignored) that authenticates API calls. Credentials last ~2 years.

### 3. Configure in Claude Code

Add to your `~/.claude.json` or project `.claude/settings.json`:

```json
{
  "mcpServers": {
    "ytmusic": {
      "command": "python",
      "args": ["C:/path/to/ytmusic-mcp/server.py"]
    }
  }
}
```

Restart Claude Code. The tools will appear automatically.

## Usage Examples

Once connected, you can ask Claude things like:

- *"Search for Bonobo Kerala on YouTube Music"*
- *"Add these 10 tracks to my deep focus playlist"*
- *"Remove all tracks with lyrics from playlist PLLU28..."*
- *"Create a new playlist called Coding Vibes"*
- *"Show me all my playlists"*

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `YTMUSIC_AUTH_PATH` | `./browser.json` | Path to auth file |

## Security

- `browser.json` contains your YouTube session cookies — **never commit it**
- The `.gitignore` excludes auth files by default
- No data is sent anywhere except YouTube Music's API

## License

MIT

---

Crafted by [Cleanlystudio](https://cleanlystudio.com)

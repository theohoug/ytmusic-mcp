"""
@file YouTube Music MCP Server
@author Cleanlystudio
"""
import json
import os
from pathlib import Path
from mcp.server.fastmcp import FastMCP

from ytmusicapi import YTMusic

mcp = FastMCP("ytmusic")

AUTH_PATH = os.environ.get("YTMUSIC_AUTH_PATH", str(Path(__file__).parent / "browser.json"))


def get_ytm() -> YTMusic:
    if not Path(AUTH_PATH).exists():
        raise FileNotFoundError(
            f"Auth file not found at {AUTH_PATH}. "
            "Run 'python setup_auth.py' first to authenticate."
        )
    return YTMusic(AUTH_PATH)


@mcp.tool()
def search_tracks(query: str, limit: int = 10) -> str:
    """Search for tracks on YouTube Music.

    Args:
        query: Search query (artist, track name, etc.)
        limit: Max number of results (default 10)
    """
    ytm = get_ytm()
    results = ytm.search(query, filter="songs", limit=limit)
    tracks = []
    for r in results:
        artists = ", ".join(a["name"] for a in r.get("artists", []))
        tracks.append({
            "videoId": r.get("videoId"),
            "title": r.get("title"),
            "artists": artists,
            "album": r.get("album", {}).get("name") if r.get("album") else None,
            "duration": r.get("duration"),
        })
    return json.dumps(tracks, ensure_ascii=False, indent=2)


@mcp.tool()
def search_videos(query: str, limit: int = 10) -> str:
    """Search for videos on YouTube Music (useful for remixes, live versions).

    Args:
        query: Search query
        limit: Max number of results (default 10)
    """
    ytm = get_ytm()
    results = ytm.search(query, filter="videos", limit=limit)
    videos = []
    for r in results:
        artists = ", ".join(a["name"] for a in r.get("artists", []))
        videos.append({
            "videoId": r.get("videoId"),
            "title": r.get("title"),
            "artists": artists,
            "duration": r.get("duration"),
        })
    return json.dumps(videos, ensure_ascii=False, indent=2)


@mcp.tool()
def get_playlist(playlist_id: str) -> str:
    """Get all tracks from a YouTube Music playlist.

    Args:
        playlist_id: The playlist ID (from URL after list=)
    """
    ytm = get_ytm()
    playlist = ytm.get_playlist(playlist_id, limit=None)
    result = {
        "id": playlist.get("id"),
        "title": playlist.get("title"),
        "description": playlist.get("description"),
        "trackCount": playlist.get("trackCount"),
        "tracks": [],
    }
    for t in playlist.get("tracks", []):
        artists = ", ".join(a["name"] for a in t.get("artists", []) if a)
        result["tracks"].append({
            "videoId": t.get("videoId"),
            "setVideoId": t.get("setVideoId"),
            "title": t.get("title"),
            "artists": artists,
            "album": t.get("album", {}).get("name") if t.get("album") else None,
            "duration": t.get("duration"),
        })
    return json.dumps(result, ensure_ascii=False, indent=2)


@mcp.tool()
def create_playlist(title: str, description: str = "", privacy: str = "PUBLIC") -> str:
    """Create a new YouTube Music playlist.

    Args:
        title: Playlist title
        description: Playlist description
        privacy: PUBLIC, PRIVATE, or UNLISTED
    """
    ytm = get_ytm()
    playlist_id = ytm.create_playlist(title, description, privacy_status=privacy)
    return json.dumps({"playlistId": playlist_id}, ensure_ascii=False)


@mcp.tool()
def add_tracks(playlist_id: str, video_ids: list[str], duplicates: bool = False) -> str:
    """Add tracks to a YouTube Music playlist.

    Args:
        playlist_id: Target playlist ID
        video_ids: List of video IDs to add
        duplicates: Allow duplicate tracks (default false)
    """
    ytm = get_ytm()
    result = ytm.add_playlist_items(playlist_id, videoIds=video_ids, duplicates=duplicates)
    return json.dumps({"status": "ok", "result": str(result)}, ensure_ascii=False)


@mcp.tool()
def remove_tracks(playlist_id: str, video_ids: list[str]) -> str:
    """Remove tracks from a YouTube Music playlist by video ID.

    Args:
        playlist_id: Playlist ID
        video_ids: List of video IDs to remove
    """
    ytm = get_ytm()
    playlist = ytm.get_playlist(playlist_id, limit=None)
    to_remove = []
    for track in playlist.get("tracks", []):
        if track.get("videoId") in video_ids:
            to_remove.append(track)

    if not to_remove:
        return json.dumps({"status": "error", "message": "No matching tracks found"})

    result = ytm.remove_playlist_items(playlist_id, videos=to_remove)
    removed_titles = [t.get("title") for t in to_remove]
    return json.dumps({
        "status": "ok",
        "removed": removed_titles,
        "result": str(result),
    }, ensure_ascii=False)


@mcp.tool()
def remove_tracks_by_title(playlist_id: str, titles: list[str]) -> str:
    """Remove tracks from a playlist by matching title (case-insensitive, partial match).

    Args:
        playlist_id: Playlist ID
        titles: List of track titles to search and remove
    """
    ytm = get_ytm()
    playlist = ytm.get_playlist(playlist_id, limit=None)
    to_remove = []
    titles_lower = [t.lower() for t in titles]

    for track in playlist.get("tracks", []):
        track_title = (track.get("title") or "").lower()
        for search_title in titles_lower:
            if search_title in track_title or track_title in search_title:
                to_remove.append(track)
                break

    if not to_remove:
        return json.dumps({"status": "error", "message": "No matching tracks found"})

    result = ytm.remove_playlist_items(playlist_id, videos=to_remove)
    removed_titles = [t.get("title") for t in to_remove]
    return json.dumps({
        "status": "ok",
        "removed": removed_titles,
        "result": str(result),
    }, ensure_ascii=False)


@mcp.tool()
def edit_playlist(
    playlist_id: str,
    title: str | None = None,
    description: str | None = None,
    privacy: str | None = None,
) -> str:
    """Edit a YouTube Music playlist's metadata.

    Args:
        playlist_id: Playlist ID
        title: New title (optional)
        description: New description (optional)
        privacy: New privacy status: PUBLIC, PRIVATE, UNLISTED (optional)
    """
    ytm = get_ytm()
    result = ytm.edit_playlist(
        playlist_id,
        title=title,
        description=description,
        privacyStatus=privacy,
    )
    return json.dumps({"status": "ok", "result": str(result)}, ensure_ascii=False)


@mcp.tool()
def get_my_playlists(limit: int = 25) -> str:
    """List all playlists in your YouTube Music library.

    Args:
        limit: Max number of playlists to return (default 25)
    """
    ytm = get_ytm()
    playlists = ytm.get_library_playlists(limit=limit)
    result = []
    for p in playlists:
        result.append({
            "playlistId": p.get("playlistId"),
            "title": p.get("title"),
            "count": p.get("count"),
        })
    return json.dumps(result, ensure_ascii=False, indent=2)


@mcp.tool()
def delete_playlist(playlist_id: str) -> str:
    """Delete a YouTube Music playlist. This action is irreversible.

    Args:
        playlist_id: Playlist ID to delete
    """
    ytm = get_ytm()
    result = ytm.delete_playlist(playlist_id)
    return json.dumps({"status": "ok", "result": str(result)}, ensure_ascii=False)


@mcp.tool()
def search_and_add(playlist_id: str, queries: list[str]) -> str:
    """Search for multiple tracks and add them all to a playlist in one shot.

    Args:
        playlist_id: Target playlist ID
        queries: List of search queries (e.g. ["Bonobo Kerala", "Nils Frahm Says"])
    """
    ytm = get_ytm()
    added = []
    not_found = []

    for query in queries:
        results = ytm.search(query, filter="songs", limit=1)
        if results:
            video_id = results[0].get("videoId")
            title = results[0].get("title")
            artists = ", ".join(a["name"] for a in results[0].get("artists", []))
            ytm.add_playlist_items(playlist_id, videoIds=[video_id])
            added.append({"query": query, "title": title, "artists": artists, "videoId": video_id})
        else:
            not_found.append(query)

    return json.dumps({
        "status": "ok",
        "added": added,
        "not_found": not_found,
    }, ensure_ascii=False, indent=2)


@mcp.tool()
def move_track(playlist_id: str, video_id: str, position: int) -> str:
    """Move a track to a specific position in the playlist (0-indexed).

    Args:
        playlist_id: Playlist ID
        video_id: The videoId of the track to move
        position: Target position (0 = first)
    """
    ytm = get_ytm()
    playlist = ytm.get_playlist(playlist_id, limit=None)
    tracks = playlist.get("tracks", [])

    source_track = None
    for t in tracks:
        if t.get("videoId") == video_id:
            source_track = t
            break

    if not source_track:
        return json.dumps({"status": "error", "message": "Track not found in playlist"})

    set_video_id = source_track["setVideoId"]

    if position <= 0:
        result = ytm.edit_playlist(playlist_id, moveItem=(set_video_id, tracks[0]["setVideoId"]))
    elif position >= len(tracks) - 1:
        result = ytm.edit_playlist(playlist_id, moveItem=set_video_id)
    else:
        before_set_id = tracks[position]["setVideoId"]
        result = ytm.edit_playlist(playlist_id, moveItem=(set_video_id, before_set_id))

    return json.dumps({"status": "ok", "moved": source_track.get("title"), "to_position": position}, ensure_ascii=False)


if __name__ == "__main__":
    mcp.run()

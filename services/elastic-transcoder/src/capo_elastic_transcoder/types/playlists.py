"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Playlists``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.playlist

Playlists: TypeAlias = list["capo_elastic_transcoder.types.playlist.Playlist"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Playlists:
    import capo_elastic_transcoder.types.playlist

    out: Playlists = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elastic_transcoder.types.playlist._deserialize_json(item))
    return out

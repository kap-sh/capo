"""Generated from Smithy shape ``com.amazonaws.ivs#ImportPlaybackKeyPairResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.playback_key_pair


class ImportPlaybackKeyPairResponse(TypedDict, closed=True):
    key_pair: NotRequired["capo_ivs.types.playback_key_pair.PlaybackKeyPair"]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportPlaybackKeyPairResponse:
    out: ImportPlaybackKeyPairResponse = {}  # type: ignore[typeddict-item]
    if data.get("keyPair") is not None:
        import capo_ivs.types.playback_key_pair

        out["key_pair"] = capo_ivs.types.playback_key_pair._deserialize_json(
            data["keyPair"]
        )
    return out

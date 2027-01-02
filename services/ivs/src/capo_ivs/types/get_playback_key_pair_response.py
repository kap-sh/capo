"""Generated from Smithy shape ``com.amazonaws.ivs#GetPlaybackKeyPairResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.playback_key_pair


class GetPlaybackKeyPairResponse(TypedDict, closed=True):
    key_pair: NotRequired["capo_ivs.types.playback_key_pair.PlaybackKeyPair"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPlaybackKeyPairResponse:
    out: GetPlaybackKeyPairResponse = {}  # type: ignore[typeddict-item]
    if data.get("keyPair") is not None:
        import capo_ivs.types.playback_key_pair

        out["key_pair"] = capo_ivs.types.playback_key_pair._deserialize_json(
            data["keyPair"]
        )
    return out

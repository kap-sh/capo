"""Generated from Smithy shape ``com.amazonaws.ivs#PlaybackKeyPairList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.playback_key_pair_summary

PlaybackKeyPairList: TypeAlias = list[
    "capo_ivs.types.playback_key_pair_summary.PlaybackKeyPairSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PlaybackKeyPairList:
    import capo_ivs.types.playback_key_pair_summary

    out: PlaybackKeyPairList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.playback_key_pair_summary._deserialize_json(item))
    return out

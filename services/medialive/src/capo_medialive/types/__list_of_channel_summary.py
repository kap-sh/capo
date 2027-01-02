"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfChannelSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.channel_summary

__listOfChannelSummary: TypeAlias = list[
    "capo_medialive.types.channel_summary.ChannelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfChannelSummary:
    import capo_medialive.types.channel_summary

    out: __listOfChannelSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.channel_summary._deserialize_json(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#SubChannelSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.sub_channel_summary

SubChannelSummaryList: TypeAlias = list[
    "capo_chime_sdk_messaging.types.sub_channel_summary.SubChannelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubChannelSummaryList:
    import capo_chime_sdk_messaging.types.sub_channel_summary

    out: SubChannelSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_messaging.types.sub_channel_summary._deserialize_json(item)
        )
    return out

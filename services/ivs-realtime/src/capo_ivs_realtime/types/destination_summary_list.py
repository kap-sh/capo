"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#DestinationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.destination_summary

DestinationSummaryList: TypeAlias = list[
    "capo_ivs_realtime.types.destination_summary.DestinationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DestinationSummaryList:
    import capo_ivs_realtime.types.destination_summary

    out: DestinationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs_realtime.types.destination_summary._deserialize_json(item))
    return out

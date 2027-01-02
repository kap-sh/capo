"""Generated from Smithy shape ``com.amazonaws.xray#UnprocessedStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.unprocessed_statistics

UnprocessedStatisticsList: TypeAlias = list[
    "capo_xray.types.unprocessed_statistics.UnprocessedStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedStatisticsList:
    import capo_xray.types.unprocessed_statistics

    out: UnprocessedStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.unprocessed_statistics._deserialize_json(item))
    return out

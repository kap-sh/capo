"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#UnusedAccessTypeStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.unused_access_type_statistics

UnusedAccessTypeStatisticsList: TypeAlias = list[
    "capo_accessanalyzer.types.unused_access_type_statistics.UnusedAccessTypeStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnusedAccessTypeStatisticsList:
    import capo_accessanalyzer.types.unused_access_type_statistics

    out: UnusedAccessTypeStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.unused_access_type_statistics._deserialize_json(
                item
            )
        )
    return out

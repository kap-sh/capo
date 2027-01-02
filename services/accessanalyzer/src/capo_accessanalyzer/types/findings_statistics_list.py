"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingsStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.findings_statistics

FindingsStatisticsList: TypeAlias = list[
    "capo_accessanalyzer.types.findings_statistics.FindingsStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingsStatisticsList:
    import capo_accessanalyzer.types.findings_statistics

    out: FindingsStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.findings_statistics._deserialize_json(item)
        )
    return out

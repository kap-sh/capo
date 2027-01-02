"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListAntipatternSeveritySummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.antipattern_severity_summary

ListAntipatternSeveritySummary: TypeAlias = list[
    "capo_migrationhubstrategy.types.antipattern_severity_summary.AntipatternSeveritySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListAntipatternSeveritySummary:
    import capo_migrationhubstrategy.types.antipattern_severity_summary

    out: ListAntipatternSeveritySummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.antipattern_severity_summary._deserialize_json(
                item
            )
        )
    return out

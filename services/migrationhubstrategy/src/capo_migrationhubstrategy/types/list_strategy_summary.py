"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListStrategySummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.strategy_summary

ListStrategySummary: TypeAlias = list[
    "capo_migrationhubstrategy.types.strategy_summary.StrategySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListStrategySummary:
    import capo_migrationhubstrategy.types.strategy_summary

    out: ListStrategySummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.strategy_summary._deserialize_json(item)
        )
    return out

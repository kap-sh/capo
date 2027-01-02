"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#Collectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.collector

Collectors: TypeAlias = list["capo_migrationhubstrategy.types.collector.Collector"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Collectors:
    import capo_migrationhubstrategy.types.collector

    out: Collectors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_migrationhubstrategy.types.collector._deserialize_json(item))
    return out

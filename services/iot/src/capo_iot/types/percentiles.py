"""Generated from Smithy shape ``com.amazonaws.iot#Percentiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.percent_pair

Percentiles: TypeAlias = list["capo_iot.types.percent_pair.PercentPair"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Percentiles:
    import capo_iot.types.percent_pair

    out: Percentiles = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.percent_pair._deserialize_json(item))
    return out

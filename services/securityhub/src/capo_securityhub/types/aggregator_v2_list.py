"""Generated from Smithy shape ``com.amazonaws.securityhub#AggregatorV2List``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aggregator_v2

AggregatorV2List: TypeAlias = list["capo_securityhub.types.aggregator_v2.AggregatorV2"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AggregatorV2List:
    import capo_securityhub.types.aggregator_v2

    out: AggregatorV2List = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.aggregator_v2._deserialize_json(item))
    return out

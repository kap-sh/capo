"""Generated from Smithy shape ``com.amazonaws.securityhub#FindingAggregatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.finding_aggregator

FindingAggregatorList: TypeAlias = list[
    "capo_securityhub.types.finding_aggregator.FindingAggregator"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingAggregatorList:
    import capo_securityhub.types.finding_aggregator

    out: FindingAggregatorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.finding_aggregator._deserialize_json(item))
    return out

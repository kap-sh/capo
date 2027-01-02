"""Generated from Smithy shape ``com.amazonaws.notifications#AggregationKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.aggregation_key

AggregationKeys: TypeAlias = list[
    "capo_notifications.types.aggregation_key.AggregationKey"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AggregationKeys:
    import capo_notifications.types.aggregation_key

    out: AggregationKeys = []
    for item in data:
        if item is None:
            continue
        out.append(capo_notifications.types.aggregation_key._deserialize_json(item))
    return out

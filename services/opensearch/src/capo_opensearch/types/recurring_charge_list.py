"""Generated from Smithy shape ``com.amazonaws.opensearch#RecurringChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.recurring_charge

RecurringChargeList: TypeAlias = list[
    "capo_opensearch.types.recurring_charge.RecurringCharge"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecurringChargeList:
    import capo_opensearch.types.recurring_charge

    out: RecurringChargeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.recurring_charge._deserialize_json(item))
    return out

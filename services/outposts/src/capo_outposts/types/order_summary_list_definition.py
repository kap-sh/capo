"""Generated from Smithy shape ``com.amazonaws.outposts#OrderSummaryListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.order_summary

OrderSummaryListDefinition: TypeAlias = list[
    "capo_outposts.types.order_summary.OrderSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OrderSummaryListDefinition:
    import capo_outposts.types.order_summary

    out: OrderSummaryListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.order_summary._deserialize_json(item))
    return out

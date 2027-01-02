"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListCustomLineItemFlatChargeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.custom_line_item_charge_value


class ListCustomLineItemFlatChargeDetails(TypedDict, closed=True):
    charge_value: "capo_billingconductor.types.custom_line_item_charge_value.CustomLineItemChargeValue"
    """<p> The custom line item's fixed charge value in USD. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCustomLineItemFlatChargeDetails:
    out: ListCustomLineItemFlatChargeDetails = {}  # type: ignore[typeddict-item]
    if data.get("ChargeValue") is not None:
        out["charge_value"] = float(data["ChargeValue"])
    else:
        out["charge_value"] = 0.0
    return out

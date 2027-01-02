"""Generated from Smithy shape ``com.amazonaws.billingconductor#UpdateCustomLineItemFlatChargeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.custom_line_item_charge_value


class UpdateCustomLineItemFlatChargeDetails(TypedDict, closed=True):
    charge_value: "capo_billingconductor.types.custom_line_item_charge_value.CustomLineItemChargeValue"
    """<p> The custom line item's new fixed charge value in USD. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCustomLineItemFlatChargeDetails) -> dict:
    out: dict = {}
    out["ChargeValue"] = (
        "NaN"
        if value["charge_value"] != value["charge_value"]
        else "Infinity"
        if value["charge_value"] == float("inf")
        else "-Infinity"
        if value["charge_value"] == float("-inf")
        else value["charge_value"]
    )
    return out

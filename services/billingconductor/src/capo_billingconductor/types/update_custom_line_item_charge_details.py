"""Generated from Smithy shape ``com.amazonaws.billingconductor#UpdateCustomLineItemChargeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.line_item_filters_list
    import capo_billingconductor.types.update_custom_line_item_flat_charge_details
    import capo_billingconductor.types.update_custom_line_item_percentage_charge_details


class UpdateCustomLineItemChargeDetails(TypedDict, closed=True):
    flat: NotRequired[
        "capo_billingconductor.types.update_custom_line_item_flat_charge_details.UpdateCustomLineItemFlatChargeDetails"
    ]
    """<p> An <code>UpdateCustomLineItemFlatChargeDetails</code> that describes the new charge details of a flat custom line item. </p>"""
    percentage: NotRequired[
        "capo_billingconductor.types.update_custom_line_item_percentage_charge_details.UpdateCustomLineItemPercentageChargeDetails"
    ]
    """<p> An <code>UpdateCustomLineItemPercentageChargeDetails</code> that describes the new charge details of a percentage custom line item. </p>"""
    line_item_filters: NotRequired[
        "capo_billingconductor.types.line_item_filters_list.LineItemFiltersList"
    ]
    """<p>A representation of the line item filter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCustomLineItemChargeDetails) -> dict:
    out: dict = {}
    if "flat" in value:
        import capo_billingconductor.types.update_custom_line_item_flat_charge_details

        out["Flat"] = (
            capo_billingconductor.types.update_custom_line_item_flat_charge_details._serialize_json(
                value["flat"]
            )
        )
    if "percentage" in value:
        import capo_billingconductor.types.update_custom_line_item_percentage_charge_details

        out["Percentage"] = (
            capo_billingconductor.types.update_custom_line_item_percentage_charge_details._serialize_json(
                value["percentage"]
            )
        )
    if "line_item_filters" in value:
        import capo_billingconductor.types.line_item_filters_list

        out["LineItemFilters"] = (
            capo_billingconductor.types.line_item_filters_list._serialize_json(
                value["line_item_filters"]
            )
        )
    return out

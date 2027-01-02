"""Generated from Smithy shape ``com.amazonaws.devicefarm#PurchaseOfferingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.integer
    import capo_device_farm.types.offering_identifier
    import capo_device_farm.types.offering_promotion_identifier


class PurchaseOfferingRequest(TypedDict, closed=True):
    offering_id: "capo_device_farm.types.offering_identifier.OfferingIdentifier"
    """<p>The ID of the offering.</p>"""
    quantity: "capo_device_farm.types.integer.Integer"
    """<p>The number of device slots to purchase in an offering request.</p>"""
    offering_promotion_id: NotRequired[
        "capo_device_farm.types.offering_promotion_identifier.OfferingPromotionIdentifier"
    ]
    """<p>The ID of the offering promotion to be applied to the purchase.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PurchaseOfferingRequest) -> dict:
    out: dict = {}
    out["offeringId"] = value["offering_id"]
    out["quantity"] = value["quantity"]
    if "offering_promotion_id" in value:
        out["offeringPromotionId"] = value["offering_promotion_id"]
    return out

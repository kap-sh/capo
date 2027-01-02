"""Generated from Smithy shape ``com.amazonaws.devicefarm#OfferingPromotion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.message
    import capo_device_farm.types.offering_promotion_identifier


class OfferingPromotion(TypedDict, closed=True):
    id: NotRequired[
        "capo_device_farm.types.offering_promotion_identifier.OfferingPromotionIdentifier"
    ]
    """<p>The ID of the offering promotion.</p>"""
    description: NotRequired["capo_device_farm.types.message.Message"]
    """<p>A string that describes the offering promotion.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OfferingPromotion:
    out: OfferingPromotion = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out

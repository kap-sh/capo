"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AMISecurityFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resource_id


class AMISecurityFilters(TypedDict, closed=True):
    delivery_option_id: NotRequired[
        "capo_marketplace_catalog.types.resource_id.ResourceId"
    ]
    """<p>The unique ID of the delivery option whose AMI Security assessments you want to list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AMISecurityFilters) -> dict:
    out: dict = {}
    if "delivery_option_id" in value:
        out["DeliveryOptionId"] = value["delivery_option_id"]
    return out

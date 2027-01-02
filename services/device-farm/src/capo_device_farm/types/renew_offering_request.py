"""Generated from Smithy shape ``com.amazonaws.devicefarm#RenewOfferingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.integer
    import capo_device_farm.types.offering_identifier


class RenewOfferingRequest(TypedDict, closed=True):
    offering_id: "capo_device_farm.types.offering_identifier.OfferingIdentifier"
    """<p>The ID of a request to renew an offering.</p>"""
    quantity: "capo_device_farm.types.integer.Integer"
    """<p>The quantity requested in an offering renewal.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RenewOfferingRequest) -> dict:
    out: dict = {}
    out["offeringId"] = value["offering_id"]
    out["quantity"] = value["quantity"]
    return out

"""Generated from Smithy shape ``com.amazonaws.snowball#Shipment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.string


class Shipment(TypedDict, closed=True):
    status: NotRequired["capo_snowball.types.string.String"]
    """<p>Status information for a shipment.</p>"""
    tracking_number: NotRequired["capo_snowball.types.string.String"]
    """<p>The tracking number for this job. Using this tracking number with your region's carrier's website, you can track a Snow device as the carrier transports it.</p> <p>For India, the carrier is Amazon Logistics. For all other regions, UPS is the carrier.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Shipment:
    out: Shipment = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("TrackingNumber") is not None:
        out["tracking_number"] = data["TrackingNumber"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Shipment:
    out: Shipment = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("TrackingNumber") is not None:
        out["tracking_number"] = data["TrackingNumber"]
    return out

"""Generated from Smithy shape ``com.amazonaws.outposts#ShipmentInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.shipment_carrier
    import capo_outposts.types.tracking_id


class ShipmentInformation(TypedDict, closed=True):
    shipment_tracking_number: NotRequired["capo_outposts.types.tracking_id.TrackingId"]
    """<p> The tracking number of the shipment. </p>"""
    shipment_carrier: NotRequired[
        "capo_outposts.types.shipment_carrier.ShipmentCarrier"
    ]
    """<p> The carrier of the shipment. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ShipmentInformation:
    out: ShipmentInformation = {}  # type: ignore[typeddict-item]
    if data.get("ShipmentTrackingNumber") is not None:
        out["shipment_tracking_number"] = data["ShipmentTrackingNumber"]
    if data.get("ShipmentCarrier") is not None:
        import capo_outposts.types.shipment_carrier

        out["shipment_carrier"] = (
            capo_outposts.types.shipment_carrier._deserialize_json(
                data["ShipmentCarrier"]
            )
        )
    return out

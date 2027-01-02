"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#BatchUpdateVehicleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.update_vehicle_request_items


class BatchUpdateVehicleRequest(TypedDict, closed=True):
    vehicles: (
        "capo_iotfleetwise.types.update_vehicle_request_items.updateVehicleRequestItems"
    )
    """<p> A list of information about the vehicles to update. For more information, see the API data type.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BatchUpdateVehicleRequest) -> dict:
    out: dict = {}
    import capo_iotfleetwise.types.update_vehicle_request_items

    out["vehicles"] = (
        capo_iotfleetwise.types.update_vehicle_request_items._serialize_aws_json_1_0(
            value["vehicles"]
        )
    )
    return out

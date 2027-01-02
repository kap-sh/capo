"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#CreateVehicleError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.string
    import capo_iotfleetwise.types.vehicle_name


class CreateVehicleError(TypedDict, closed=True):
    vehicle_name: NotRequired["capo_iotfleetwise.types.vehicle_name.vehicleName"]
    """<p>The ID of the vehicle with the error.</p>"""
    code: NotRequired["capo_iotfleetwise.types.string.string"]
    """<p>An HTTP error code.</p>"""
    message: NotRequired["capo_iotfleetwise.types.string.string"]
    """<p>A description of the HTTP error.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateVehicleError:
    out: CreateVehicleError = {}  # type: ignore[typeddict-item]
    if data.get("vehicleName") is not None:
        out["vehicle_name"] = data["vehicleName"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out

"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#UpdateVehicleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.arn
    import capo_iotfleetwise.types.vehicle_name


class UpdateVehicleResponse(TypedDict, closed=True):
    vehicle_name: NotRequired["capo_iotfleetwise.types.vehicle_name.vehicleName"]
    """<p>The ID of the updated vehicle.</p>"""
    arn: NotRequired["capo_iotfleetwise.types.arn.arn"]
    """<p>The ARN of the updated vehicle.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateVehicleResponse:
    out: UpdateVehicleResponse = {}  # type: ignore[typeddict-item]
    if data.get("vehicleName") is not None:
        out["vehicle_name"] = data["vehicleName"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out

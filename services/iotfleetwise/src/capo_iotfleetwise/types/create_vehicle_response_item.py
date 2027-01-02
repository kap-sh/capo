"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#CreateVehicleResponseItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.arn
    import capo_iotfleetwise.types.vehicle_name


class CreateVehicleResponseItem(TypedDict, closed=True):
    vehicle_name: NotRequired["capo_iotfleetwise.types.vehicle_name.vehicleName"]
    """<p>The unique ID of the vehicle to create.</p>"""
    arn: NotRequired["capo_iotfleetwise.types.arn.arn"]
    """<p>The ARN of the created vehicle.</p>"""
    thing_arn: NotRequired["capo_iotfleetwise.types.arn.arn"]
    """<p>The ARN of a created or validated Amazon Web Services IoT thing.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateVehicleResponseItem:
    out: CreateVehicleResponseItem = {}  # type: ignore[typeddict-item]
    if data.get("vehicleName") is not None:
        out["vehicle_name"] = data["vehicleName"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("thingArn") is not None:
        out["thing_arn"] = data["thingArn"]
    return out

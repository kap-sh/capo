"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#updateVehicleErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.update_vehicle_error

updateVehicleErrors: TypeAlias = list[
    "capo_iotfleetwise.types.update_vehicle_error.UpdateVehicleError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> updateVehicleErrors:
    import capo_iotfleetwise.types.update_vehicle_error

    out: updateVehicleErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.update_vehicle_error._deserialize_aws_json_1_0(item)
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#createVehicleErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.create_vehicle_error

createVehicleErrors: TypeAlias = list[
    "capo_iotfleetwise.types.create_vehicle_error.CreateVehicleError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> createVehicleErrors:
    import capo_iotfleetwise.types.create_vehicle_error

    out: createVehicleErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.create_vehicle_error._deserialize_aws_json_1_0(item)
        )
    return out

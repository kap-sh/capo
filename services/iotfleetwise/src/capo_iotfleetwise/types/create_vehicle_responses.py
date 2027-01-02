"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#createVehicleResponses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.create_vehicle_response_item

createVehicleResponses: TypeAlias = list[
    "capo_iotfleetwise.types.create_vehicle_response_item.CreateVehicleResponseItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> createVehicleResponses:
    import capo_iotfleetwise.types.create_vehicle_response_item

    out: createVehicleResponses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.create_vehicle_response_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out

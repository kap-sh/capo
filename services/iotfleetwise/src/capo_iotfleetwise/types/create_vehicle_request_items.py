"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#createVehicleRequestItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.create_vehicle_request_item

createVehicleRequestItems: TypeAlias = list[
    "capo_iotfleetwise.types.create_vehicle_request_item.CreateVehicleRequestItem"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: createVehicleRequestItems) -> list:
    import capo_iotfleetwise.types.create_vehicle_request_item

    out: list = []
    for item in value:
        out.append(
            capo_iotfleetwise.types.create_vehicle_request_item._serialize_aws_json_1_0(
                item
            )
        )
    return out

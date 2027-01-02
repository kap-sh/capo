"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#VehicleAssociationBehavior``."""

from typing import Literal, TypeAlias

VehicleAssociationBehavior: TypeAlias = Literal[
    "CreateIotThing",
    "ValidateIotThingExists",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VehicleAssociationBehavior) -> str:
    return value

"""Generated from Smithy shape ``com.amazonaws.comprehend#FlywheelIterationPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.flywheel_iteration_properties

FlywheelIterationPropertiesList: TypeAlias = list[
    "capo_comprehend.types.flywheel_iteration_properties.FlywheelIterationProperties"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FlywheelIterationPropertiesList:
    import capo_comprehend.types.flywheel_iteration_properties

    out: FlywheelIterationPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.flywheel_iteration_properties._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FlywheelIterationPropertiesList:
    import capo_comprehend.types.flywheel_iteration_properties

    out: FlywheelIterationPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.flywheel_iteration_properties._deserialize_cbor(item)
        )
    return out

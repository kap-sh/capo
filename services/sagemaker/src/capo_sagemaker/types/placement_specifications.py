"""Generated from Smithy shape ``com.amazonaws.sagemaker#PlacementSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.placement_specification

PlacementSpecifications: TypeAlias = list[
    "capo_sagemaker.types.placement_specification.PlacementSpecification"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PlacementSpecifications) -> list:
    import capo_sagemaker.types.placement_specification

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.placement_specification._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PlacementSpecifications:
    import capo_sagemaker.types.placement_specification

    out: PlacementSpecifications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.placement_specification._deserialize_aws_json_1_1(item)
        )
    return out

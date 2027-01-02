"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsServicePlacementStrategiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ecs_service_placement_strategies_details

AwsEcsServicePlacementStrategiesList: TypeAlias = list[
    "capo_securityhub.types.aws_ecs_service_placement_strategies_details.AwsEcsServicePlacementStrategiesDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsServicePlacementStrategiesList) -> list:
    import capo_securityhub.types.aws_ecs_service_placement_strategies_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ecs_service_placement_strategies_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEcsServicePlacementStrategiesList:
    import capo_securityhub.types.aws_ecs_service_placement_strategies_details

    out: AwsEcsServicePlacementStrategiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ecs_service_placement_strategies_details._deserialize_json(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PlacementConstraints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.placement_constraint

PlacementConstraints: TypeAlias = list[
    "capo_cloudwatch_events.types.placement_constraint.PlacementConstraint"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PlacementConstraints) -> list:
    import capo_cloudwatch_events.types.placement_constraint

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.placement_constraint._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PlacementConstraints:
    import capo_cloudwatch_events.types.placement_constraint

    out: PlacementConstraints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.placement_constraint._deserialize_aws_json_1_1(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PlacementStrategies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.placement_strategy

PlacementStrategies: TypeAlias = list[
    "capo_cloudwatch_events.types.placement_strategy.PlacementStrategy"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PlacementStrategies) -> list:
    import capo_cloudwatch_events.types.placement_strategy

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.placement_strategy._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> PlacementStrategies:
    import capo_cloudwatch_events.types.placement_strategy

    out: PlacementStrategies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.placement_strategy._deserialize_aws_json_1_1(
                item
            )
        )
    return out

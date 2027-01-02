"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PlacementStrategyType``."""

from typing import Literal, TypeAlias, cast

PlacementStrategyType: TypeAlias = Literal[
    "random",
    "spread",
    "binpack",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PlacementStrategyType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> PlacementStrategyType:
    return cast(PlacementStrategyType, data)

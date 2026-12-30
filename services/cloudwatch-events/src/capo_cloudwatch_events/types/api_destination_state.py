"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ApiDestinationState``."""

from typing import Literal, TypeAlias, cast

ApiDestinationState: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: str) -> ApiDestinationState:
    return cast(ApiDestinationState, data)

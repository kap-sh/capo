"""Generated from Smithy shape ``com.amazonaws.lightsail#Status``."""

from typing import Literal, TypeAlias, cast

Status: TypeAlias = Literal[
    "startExpired",
    "notStarted",
    "started",
    "starting",
    "stopped",
    "stopping",
    "settingUpInstance",
    "failedInstanceCreation",
    "failedStartingGUISession",
    "failedStoppingGUISession",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> Status:
    return cast(Status, data)

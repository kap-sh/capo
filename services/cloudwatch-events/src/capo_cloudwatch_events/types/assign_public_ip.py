"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#AssignPublicIp``."""

from typing import Literal, TypeAlias, cast

AssignPublicIp: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssignPublicIp) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AssignPublicIp:
    return cast(AssignPublicIp, data)

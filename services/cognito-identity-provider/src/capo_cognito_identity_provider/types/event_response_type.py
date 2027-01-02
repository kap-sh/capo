"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#EventResponseType``."""

from typing import Literal, TypeAlias, cast

EventResponseType: TypeAlias = Literal[
    "Pass",
    "Fail",
    "InProgress",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> EventResponseType:
    return cast(EventResponseType, data)

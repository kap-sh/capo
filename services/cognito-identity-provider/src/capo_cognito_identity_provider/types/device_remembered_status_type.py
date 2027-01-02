"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DeviceRememberedStatusType``."""

from typing import Literal, TypeAlias

DeviceRememberedStatusType: TypeAlias = Literal[
    "remembered",
    "not_remembered",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeviceRememberedStatusType) -> str:
    return value

"""Generated from Smithy shape ``com.amazonaws.rekognition#UserStatus``."""

from typing import Literal, TypeAlias, cast

UserStatus: TypeAlias = Literal[
    "ACTIVE",
    "UPDATING",
    "CREATING",
    "CREATED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> UserStatus:
    return cast(UserStatus, data)

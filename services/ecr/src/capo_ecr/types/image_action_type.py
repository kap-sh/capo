"""Generated from Smithy shape ``com.amazonaws.ecr#ImageActionType``."""

from typing import Literal, TypeAlias, cast

ImageActionType: TypeAlias = Literal[
    "EXPIRE",
    "TRANSITION",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ImageActionType:
    return cast(ImageActionType, data)

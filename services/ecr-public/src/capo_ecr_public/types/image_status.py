"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ImageStatus``."""

from typing import Literal, TypeAlias, cast

ImageStatus: TypeAlias = Literal[
    "ACTIVE",
    "DEPRECATED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ImageStatus:
    return cast(ImageStatus, data)

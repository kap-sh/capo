"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#AttachmentSource``."""

from typing import Literal, TypeAlias, cast

AttachmentSource: TypeAlias = Literal[
    "AWS",
    "PARTNER",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AttachmentSource) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> AttachmentSource:
    return cast(AttachmentSource, data)

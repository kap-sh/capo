"""Generated from Smithy shape ``com.amazonaws.glue#MetadataOperation``."""

from typing import Literal, TypeAlias

MetadataOperation: TypeAlias = Literal["CREATE",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MetadataOperation) -> str:
    return value

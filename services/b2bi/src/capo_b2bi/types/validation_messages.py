"""Generated from Smithy shape ``com.amazonaws.b2bi#ValidationMessages``."""

from typing import TypeAlias

ValidationMessages: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ValidationMessages:
    return [item for item in data if item is not None]

"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#AllowedValues``."""

from typing import TypeAlias

AllowedValues: TypeAlias = list["str"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AllowedValues:
    return [item for item in data if item is not None]

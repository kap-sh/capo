"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#FlagAttributeNumberList``."""

from typing import TypeAlias

FlagAttributeNumberList: TypeAlias = list["float"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FlagAttributeNumberList:
    return [float(item) for item in data if item is not None]

"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#VpcIds``."""

from typing import TypeAlias

VpcIds: TypeAlias = list["str"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VpcIds:
    return [item for item in data if item is not None]

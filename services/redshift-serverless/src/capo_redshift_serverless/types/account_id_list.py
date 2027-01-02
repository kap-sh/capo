"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#AccountIdList``."""

from typing import TypeAlias

AccountIdList: TypeAlias = list["str"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AccountIdList:
    return [item for item in data if item is not None]

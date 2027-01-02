"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#WarningMessages``."""

from typing import TypeAlias

WarningMessages: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> WarningMessages:
    return [item for item in data if item is not None]

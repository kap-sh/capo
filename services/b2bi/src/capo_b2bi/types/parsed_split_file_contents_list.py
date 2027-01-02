"""Generated from Smithy shape ``com.amazonaws.b2bi#ParsedSplitFileContentsList``."""

from typing import TypeAlias

ParsedSplitFileContentsList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ParsedSplitFileContentsList:
    return [item for item in data if item is not None]

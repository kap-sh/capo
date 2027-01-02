"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#LogGroupArnList``."""

from typing import TypeAlias

LogGroupArnList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: LogGroupArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> LogGroupArnList:
    return [item for item in data if item is not None]

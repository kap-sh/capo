"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewIdList``."""

from typing import TypeAlias

CodeReviewIdList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: CodeReviewIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CodeReviewIdList:
    return [item for item in data if item is not None]

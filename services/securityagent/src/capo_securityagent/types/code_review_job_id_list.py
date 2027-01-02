"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeReviewJobIdList``."""

from typing import TypeAlias

CodeReviewJobIdList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: CodeReviewJobIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CodeReviewJobIdList:
    return [item for item in data if item is not None]

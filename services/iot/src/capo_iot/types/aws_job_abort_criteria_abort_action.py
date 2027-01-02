"""Generated from Smithy shape ``com.amazonaws.iot#AwsJobAbortCriteriaAbortAction``."""

from typing import Literal, TypeAlias

AwsJobAbortCriteriaAbortAction: TypeAlias = Literal["CANCEL",]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsJobAbortCriteriaAbortAction) -> str:
    return value

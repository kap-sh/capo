"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#SortAsyncInvocationBy``."""

from typing import Literal, TypeAlias

SortAsyncInvocationBy: TypeAlias = Literal["SubmissionTime",]


# --- restJson1 ser/de ---
def serialize_json(value: SortAsyncInvocationBy) -> str:
    return value

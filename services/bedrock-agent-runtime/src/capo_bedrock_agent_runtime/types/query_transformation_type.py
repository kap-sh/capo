"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#QueryTransformationType``."""

from typing import Literal, TypeAlias

QueryTransformationType: TypeAlias = Literal["QUERY_DECOMPOSITION",]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryTransformationType) -> str:
    return value

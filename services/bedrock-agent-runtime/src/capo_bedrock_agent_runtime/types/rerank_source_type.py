"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankSourceType``."""

from typing import Literal, TypeAlias

RerankSourceType: TypeAlias = Literal["INLINE",]


# --- restJson1 ser/de ---
def _serialize_json(value: RerankSourceType) -> str:
    return value

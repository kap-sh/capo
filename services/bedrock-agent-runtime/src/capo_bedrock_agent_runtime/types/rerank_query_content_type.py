"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankQueryContentType``."""

from typing import Literal, TypeAlias

RerankQueryContentType: TypeAlias = Literal["TEXT",]


# --- restJson1 ser/de ---
def _serialize_json(value: RerankQueryContentType) -> str:
    return value

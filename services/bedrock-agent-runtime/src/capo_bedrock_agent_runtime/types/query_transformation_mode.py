"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#QueryTransformationMode``."""

from typing import Literal, TypeAlias

QueryTransformationMode: TypeAlias = Literal["TEXT_TO_SQL",]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryTransformationMode) -> str:
    return value

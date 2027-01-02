"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IngestionJobFilterAttribute``."""

from typing import Literal, TypeAlias

IngestionJobFilterAttribute: TypeAlias = Literal["STATUS",]


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobFilterAttribute) -> str:
    return value

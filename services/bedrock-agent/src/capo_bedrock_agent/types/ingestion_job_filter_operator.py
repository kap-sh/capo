"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IngestionJobFilterOperator``."""

from typing import Literal, TypeAlias

IngestionJobFilterOperator: TypeAlias = Literal["EQ",]


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobFilterOperator) -> str:
    return value

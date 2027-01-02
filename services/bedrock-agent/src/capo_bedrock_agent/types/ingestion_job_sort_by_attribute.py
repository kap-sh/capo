"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IngestionJobSortByAttribute``."""

from typing import Literal, TypeAlias

IngestionJobSortByAttribute: TypeAlias = Literal[
    "STATUS",
    "STARTED_AT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IngestionJobSortByAttribute) -> str:
    return value

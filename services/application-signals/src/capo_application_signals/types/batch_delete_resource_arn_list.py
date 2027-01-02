"""Generated from Smithy shape ``com.amazonaws.applicationsignals#BatchDeleteResourceArnList``."""

from typing import TypeAlias

BatchDeleteResourceArnList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteResourceArnList) -> list:
    return list(value)

"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#SharedViaList``."""

from typing import TypeAlias

SharedViaList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SharedViaList:
    return [item for item in data if item is not None]

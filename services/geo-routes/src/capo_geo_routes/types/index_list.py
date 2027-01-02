"""Generated from Smithy shape ``com.amazonaws.georoutes#IndexList``."""

from typing import TypeAlias

IndexList: TypeAlias = list["int"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IndexList:
    return [item for item in data if item is not None]

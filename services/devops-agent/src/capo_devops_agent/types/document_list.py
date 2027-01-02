"""Generated from Smithy shape ``com.amazonaws.devopsagent#DocumentList``."""

from typing import TypeAlias

DocumentList: TypeAlias = list["object"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentList:
    return [item for item in data if item is not None]

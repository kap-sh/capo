"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#TagKeyList``."""

from typing import TypeAlias

TagKeyList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)

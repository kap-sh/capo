"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#TagKeyList``."""

from typing import TypeAlias

TagKeyList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)

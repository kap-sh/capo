"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#ProductCodeList``."""

from typing import TypeAlias

ProductCodeList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProductCodeList:
    return [item for item in data if item is not None]

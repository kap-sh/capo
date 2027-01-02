"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssetIdList``."""

from typing import TypeAlias

AssetIdList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetIdList) -> list:
    return list(value)

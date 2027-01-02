"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#Files``."""

from typing import TypeAlias

Files: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Files:
    return [item for item in data if item is not None]

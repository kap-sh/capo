"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveMetadata``."""

from typing import TypeAlias

AgenticRetrieveMetadata: TypeAlias = dict["str", "object"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgenticRetrieveMetadata:
    out: AgenticRetrieveMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out

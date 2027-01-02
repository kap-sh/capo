"""Generated from Smithy shape ``com.amazonaws.qapps#PresignedUrlFields``."""

from typing import TypeAlias

PresignedUrlFields: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PresignedUrlFields:
    out: PresignedUrlFields = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out

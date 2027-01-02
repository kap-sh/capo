"""Generated from Smithy shape ``com.amazonaws.mpa#SessionMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.session_key
    import capo_mpa.types.session_value

SessionMetadata: TypeAlias = dict[
    "capo_mpa.types.session_key.SessionKey", "capo_mpa.types.session_value.SessionValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SessionMetadata:
    out: SessionMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out

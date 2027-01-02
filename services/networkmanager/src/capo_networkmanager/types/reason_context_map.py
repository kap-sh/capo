"""Generated from Smithy shape ``com.amazonaws.networkmanager#ReasonContextMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.reason_context_key
    import capo_networkmanager.types.reason_context_value

ReasonContextMap: TypeAlias = dict[
    "capo_networkmanager.types.reason_context_key.ReasonContextKey",
    "capo_networkmanager.types.reason_context_value.ReasonContextValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReasonContextMap:
    out: ReasonContextMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out

"""Generated from Smithy shape ``com.amazonaws.networkmanager#ExceptionContextMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.exception_context_key
    import capo_networkmanager.types.exception_context_value

ExceptionContextMap: TypeAlias = dict[
    "capo_networkmanager.types.exception_context_key.ExceptionContextKey",
    "capo_networkmanager.types.exception_context_value.ExceptionContextValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExceptionContextMap:
    out: ExceptionContextMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out

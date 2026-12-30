"""Generated from Smithy shape ``com.amazonaws.xray#ErrorRootCauses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.error_root_cause

ErrorRootCauses: TypeAlias = list["capo_xray.types.error_root_cause.ErrorRootCause"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ErrorRootCauses:
    import capo_xray.types.error_root_cause

    out: ErrorRootCauses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.error_root_cause.deserialize_json(item))
    return out

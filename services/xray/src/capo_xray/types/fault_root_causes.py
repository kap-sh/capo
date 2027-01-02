"""Generated from Smithy shape ``com.amazonaws.xray#FaultRootCauses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.fault_root_cause

FaultRootCauses: TypeAlias = list["capo_xray.types.fault_root_cause.FaultRootCause"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FaultRootCauses:
    import capo_xray.types.fault_root_cause

    out: FaultRootCauses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.fault_root_cause._deserialize_json(item))
    return out

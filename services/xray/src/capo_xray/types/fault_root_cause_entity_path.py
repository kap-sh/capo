"""Generated from Smithy shape ``com.amazonaws.xray#FaultRootCauseEntityPath``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.fault_root_cause_entity

FaultRootCauseEntityPath: TypeAlias = list[
    "capo_xray.types.fault_root_cause_entity.FaultRootCauseEntity"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FaultRootCauseEntityPath:
    import capo_xray.types.fault_root_cause_entity

    out: FaultRootCauseEntityPath = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.fault_root_cause_entity.deserialize_json(item))
    return out

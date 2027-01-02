"""Generated from Smithy shape ``com.amazonaws.auditmanager#ControlSets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.control_set

ControlSets: TypeAlias = list["capo_auditmanager.types.control_set.ControlSet"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlSets:
    import capo_auditmanager.types.control_set

    out: ControlSets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_auditmanager.types.control_set._deserialize_json(item))
    return out

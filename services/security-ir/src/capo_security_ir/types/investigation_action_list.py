"""Generated from Smithy shape ``com.amazonaws.securityir#InvestigationActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.investigation_action

InvestigationActionList: TypeAlias = list[
    "capo_security_ir.types.investigation_action.InvestigationAction"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InvestigationActionList:
    import capo_security_ir.types.investigation_action

    out: InvestigationActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_security_ir.types.investigation_action._deserialize_json(item))
    return out

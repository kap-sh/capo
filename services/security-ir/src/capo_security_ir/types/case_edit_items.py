"""Generated from Smithy shape ``com.amazonaws.securityir#CaseEditItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.case_edit_item

CaseEditItems: TypeAlias = list["capo_security_ir.types.case_edit_item.CaseEditItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CaseEditItems:
    import capo_security_ir.types.case_edit_item

    out: CaseEditItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_security_ir.types.case_edit_item._deserialize_json(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.tnb#OverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_tnb.types.tosca_override

OverrideList: TypeAlias = list["capo_tnb.types.tosca_override.ToscaOverride"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OverrideList:
    import capo_tnb.types.tosca_override

    out: OverrideList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_tnb.types.tosca_override._deserialize_json(item))
    return out

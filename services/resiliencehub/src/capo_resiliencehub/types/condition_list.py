"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.condition

ConditionList: TypeAlias = list["capo_resiliencehub.types.condition.Condition"]


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionList) -> list:
    import capo_resiliencehub.types.condition

    out: list = []
    for item in value:
        out.append(capo_resiliencehub.types.condition._serialize_json(item))
    return out

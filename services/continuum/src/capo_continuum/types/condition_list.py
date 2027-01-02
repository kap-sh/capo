"""Generated from Smithy shape ``com.amazonaws.continuum#ConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.condition

ConditionList: TypeAlias = list["capo_continuum.types.condition.Condition"]


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionList) -> list:
    import capo_continuum.types.condition

    out: list = []
    for item in value:
        out.append(capo_continuum.types.condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ConditionList:
    import capo_continuum.types.condition

    out: ConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.condition._deserialize_json(item))
    return out

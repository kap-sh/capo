"""Generated from Smithy shape ``com.amazonaws.connectcases#BooleanConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.boolean_condition

BooleanConditionList: TypeAlias = list[
    "capo_connectcases.types.boolean_condition.BooleanCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BooleanConditionList) -> list:
    import capo_connectcases.types.boolean_condition

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.boolean_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> BooleanConditionList:
    import capo_connectcases.types.boolean_condition

    out: BooleanConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.boolean_condition._deserialize_json(item))
    return out

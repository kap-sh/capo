"""Generated from Smithy shape ``com.amazonaws.backupsearch#StringConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.string_condition

StringConditionList: TypeAlias = list[
    "capo_backupsearch.types.string_condition.StringCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StringConditionList) -> list:
    import capo_backupsearch.types.string_condition

    out: list = []
    for item in value:
        out.append(capo_backupsearch.types.string_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> StringConditionList:
    import capo_backupsearch.types.string_condition

    out: StringConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backupsearch.types.string_condition._deserialize_json(item))
    return out

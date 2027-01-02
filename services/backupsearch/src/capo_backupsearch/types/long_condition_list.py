"""Generated from Smithy shape ``com.amazonaws.backupsearch#LongConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.long_condition

LongConditionList: TypeAlias = list[
    "capo_backupsearch.types.long_condition.LongCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LongConditionList) -> list:
    import capo_backupsearch.types.long_condition

    out: list = []
    for item in value:
        out.append(capo_backupsearch.types.long_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> LongConditionList:
    import capo_backupsearch.types.long_condition

    out: LongConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backupsearch.types.long_condition._deserialize_json(item))
    return out

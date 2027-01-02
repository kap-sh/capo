"""Generated from Smithy shape ``com.amazonaws.backupsearch#TimeConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.time_condition

TimeConditionList: TypeAlias = list[
    "capo_backupsearch.types.time_condition.TimeCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TimeConditionList) -> list:
    import capo_backupsearch.types.time_condition

    out: list = []
    for item in value:
        out.append(capo_backupsearch.types.time_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TimeConditionList:
    import capo_backupsearch.types.time_condition

    out: TimeConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backupsearch.types.time_condition._deserialize_json(item))
    return out

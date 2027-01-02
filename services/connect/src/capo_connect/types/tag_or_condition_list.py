"""Generated from Smithy shape ``com.amazonaws.connect#TagOrConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.tag_and_condition_list

TagOrConditionList: TypeAlias = list[
    "capo_connect.types.tag_and_condition_list.TagAndConditionList"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TagOrConditionList) -> list:
    import capo_connect.types.tag_and_condition_list

    out: list = []
    for item in value:
        out.append(capo_connect.types.tag_and_condition_list._serialize_json(item))
    return out

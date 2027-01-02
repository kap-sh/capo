"""Generated from Smithy shape ``com.amazonaws.deadline#IntStringListList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.nested_int_string_list

IntStringListList: TypeAlias = list[
    "capo_deadline.types.nested_int_string_list.NestedIntStringList"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntStringListList) -> list:
    import capo_deadline.types.nested_int_string_list

    out: list = []
    for item in value:
        out.append(capo_deadline.types.nested_int_string_list._serialize_json(item))
    return out


def _deserialize_json(data: list) -> IntStringListList:
    import capo_deadline.types.nested_int_string_list

    out: IntStringListList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.nested_int_string_list._deserialize_json(item))
    return out

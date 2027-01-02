"""Generated from Smithy shape ``com.amazonaws.connectcases#BatchGetFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.get_field_response

BatchGetFieldList: TypeAlias = list[
    "capo_connectcases.types.get_field_response.GetFieldResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetFieldList:
    import capo_connectcases.types.get_field_response

    out: BatchGetFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.get_field_response._deserialize_json(item))
    return out

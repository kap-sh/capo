"""Generated from Smithy shape ``com.amazonaws.appsync#TypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.type

TypeList: TypeAlias = list["capo_appsync.types.type.Type"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TypeList:
    import capo_appsync.types.type

    out: TypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.type.deserialize_json(item))
    return out

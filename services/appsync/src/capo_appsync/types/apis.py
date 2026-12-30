"""Generated from Smithy shape ``com.amazonaws.appsync#Apis``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.api

Apis: TypeAlias = list["capo_appsync.types.api.Api"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Apis:
    import capo_appsync.types.api

    out: Apis = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.api.deserialize_json(item))
    return out

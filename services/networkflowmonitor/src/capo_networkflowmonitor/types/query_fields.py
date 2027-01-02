"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#QueryFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.query_field

QueryFields: TypeAlias = list["capo_networkflowmonitor.types.query_field.QueryField"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryFields:
    import capo_networkflowmonitor.types.query_field

    out: QueryFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkflowmonitor.types.query_field._deserialize_json(item))
    return out

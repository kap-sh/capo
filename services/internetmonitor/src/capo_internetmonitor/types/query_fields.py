"""Generated from Smithy shape ``com.amazonaws.internetmonitor#QueryFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_internetmonitor.types.query_field

QueryFields: TypeAlias = list["capo_internetmonitor.types.query_field.QueryField"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryFields:
    import capo_internetmonitor.types.query_field

    out: QueryFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_internetmonitor.types.query_field._deserialize_json(item))
    return out

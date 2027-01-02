"""Generated from Smithy shape ``com.amazonaws.resourcegroups#QueryErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.query_error

QueryErrorList: TypeAlias = list["capo_resource_groups.types.query_error.QueryError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryErrorList:
    import capo_resource_groups.types.query_error

    out: QueryErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resource_groups.types.query_error._deserialize_json(item))
    return out

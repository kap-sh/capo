"""Generated from Smithy shape ``com.amazonaws.neptunedata#GremlinQueries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptunedata.types.gremlin_query_status

GremlinQueries: TypeAlias = list[
    "capo_neptunedata.types.gremlin_query_status.GremlinQueryStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GremlinQueries:
    import capo_neptunedata.types.gremlin_query_status

    out: GremlinQueries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptunedata.types.gremlin_query_status._deserialize_json(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.opensearch#DirectQueryDataSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.direct_query_data_source

DirectQueryDataSourceList: TypeAlias = list[
    "capo_opensearch.types.direct_query_data_source.DirectQueryDataSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DirectQueryDataSourceList:
    import capo_opensearch.types.direct_query_data_source

    out: DirectQueryDataSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearch.types.direct_query_data_source._deserialize_json(item)
        )
    return out

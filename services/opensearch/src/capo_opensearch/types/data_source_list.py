"""Generated from Smithy shape ``com.amazonaws.opensearch#DataSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.data_source_details

DataSourceList: TypeAlias = list[
    "capo_opensearch.types.data_source_details.DataSourceDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSourceList:
    import capo_opensearch.types.data_source_details

    out: DataSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.data_source_details._deserialize_json(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.opensearch#DataSources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.data_source

DataSources: TypeAlias = list["capo_opensearch.types.data_source.DataSource"]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSources) -> list:
    import capo_opensearch.types.data_source

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.data_source._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DataSources:
    import capo_opensearch.types.data_source

    out: DataSources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.data_source._deserialize_json(item))
    return out

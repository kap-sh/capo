"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#DataSources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.data_source

DataSources: TypeAlias = list["capo_observabilityadmin.types.data_source.DataSource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSources:
    import capo_observabilityadmin.types.data_source

    out: DataSources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_observabilityadmin.types.data_source._deserialize_json(item))
    return out

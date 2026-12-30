"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_source

DataSourceList: TypeAlias = list["capo_quicksight.types.data_source.DataSource"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DataSourceList:
    import capo_quicksight.types.data_source

    out: DataSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.data_source.deserialize_json(item))
    return out

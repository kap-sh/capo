"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetColumnIdMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_column_id_mapping

DataSetColumnIdMappingList: TypeAlias = list[
    "capo_quicksight.types.data_set_column_id_mapping.DataSetColumnIdMapping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetColumnIdMappingList) -> list:
    import capo_quicksight.types.data_set_column_id_mapping

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.data_set_column_id_mapping._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> DataSetColumnIdMappingList:
    import capo_quicksight.types.data_set_column_id_mapping

    out: DataSetColumnIdMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.data_set_column_id_mapping._deserialize_json(item)
        )
    return out

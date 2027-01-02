"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ColumnMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.synthetic_data_column_properties

ColumnMappingList: TypeAlias = list[
    "capo_cleanrooms.types.synthetic_data_column_properties.SyntheticDataColumnProperties"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnMappingList) -> list:
    import capo_cleanrooms.types.synthetic_data_column_properties

    out: list = []
    for item in value:
        out.append(
            capo_cleanrooms.types.synthetic_data_column_properties._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ColumnMappingList:
    import capo_cleanrooms.types.synthetic_data_column_properties

    out: ColumnMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.synthetic_data_column_properties._deserialize_json(
                item
            )
        )
    return out

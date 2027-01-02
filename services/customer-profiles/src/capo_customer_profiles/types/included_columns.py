"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IncludedColumns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.column_names_list

IncludedColumns: TypeAlias = dict[
    "str", "capo_customer_profiles.types.column_names_list.ColumnNamesList"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: IncludedColumns) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_customer_profiles.types.column_names_list

        out[key] = capo_customer_profiles.types.column_names_list._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> IncludedColumns:
    out: IncludedColumns = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_customer_profiles.types.column_names_list

        out[key] = capo_customer_profiles.types.column_names_list._deserialize_json(
            value
        )
    return out

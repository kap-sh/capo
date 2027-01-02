"""Generated from Smithy shape ``com.amazonaws.appsync#DataSourceIntrospectionModelIndexes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.data_source_introspection_model_index

DataSourceIntrospectionModelIndexes: TypeAlias = list[
    "capo_appsync.types.data_source_introspection_model_index.DataSourceIntrospectionModelIndex"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSourceIntrospectionModelIndexes:
    import capo_appsync.types.data_source_introspection_model_index

    out: DataSourceIntrospectionModelIndexes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appsync.types.data_source_introspection_model_index._deserialize_json(
                item
            )
        )
    return out

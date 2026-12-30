"""Generated from Smithy shape ``com.amazonaws.appsync#DataSourceIntrospectionModels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.data_source_introspection_model

DataSourceIntrospectionModels: TypeAlias = list[
    "capo_appsync.types.data_source_introspection_model.DataSourceIntrospectionModel"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> DataSourceIntrospectionModels:
    import capo_appsync.types.data_source_introspection_model

    out: DataSourceIntrospectionModels = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appsync.types.data_source_introspection_model.deserialize_json(item)
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.appsync#DataSourceIntrospectionModelFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.data_source_introspection_model_field

DataSourceIntrospectionModelFields: TypeAlias = list[
    "capo_appsync.types.data_source_introspection_model_field.DataSourceIntrospectionModelField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSourceIntrospectionModelFields:
    import capo_appsync.types.data_source_introspection_model_field

    out: DataSourceIntrospectionModelFields = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appsync.types.data_source_introspection_model_field._deserialize_json(
                item
            )
        )
    return out

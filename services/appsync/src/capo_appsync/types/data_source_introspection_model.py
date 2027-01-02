"""Generated from Smithy shape ``com.amazonaws.appsync#DataSourceIntrospectionModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.data_source_introspection_model_fields
    import capo_appsync.types.data_source_introspection_model_index
    import capo_appsync.types.data_source_introspection_model_indexes
    import capo_appsync.types.string


class DataSourceIntrospectionModel(TypedDict, closed=True):
    name: NotRequired["capo_appsync.types.string.String"]
    """<p>The name of the model. For example, this could be the name of a single table in a database.</p>"""
    fields: NotRequired[
        "capo_appsync.types.data_source_introspection_model_fields.DataSourceIntrospectionModelFields"
    ]
    """<p>The <code>DataSourceIntrospectionModelField</code> object data.</p>"""
    primary_key: NotRequired[
        "capo_appsync.types.data_source_introspection_model_index.DataSourceIntrospectionModelIndex"
    ]
    """<p>The primary key stored as a <code>DataSourceIntrospectionModelIndex</code> object.</p>"""
    indexes: NotRequired[
        "capo_appsync.types.data_source_introspection_model_indexes.DataSourceIntrospectionModelIndexes"
    ]
    """<p>The array of <code>DataSourceIntrospectionModelIndex</code> objects.</p>"""
    sdl: NotRequired["capo_appsync.types.string.String"]
    """<p>Contains the output of the SDL that was generated from the introspected types. This is controlled by the <code>includeModelsSDL</code> parameter of the <code>GetDataSourceIntrospection</code> operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSourceIntrospectionModel:
    out: DataSourceIntrospectionModel = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("fields") is not None:
        import capo_appsync.types.data_source_introspection_model_fields

        out["fields"] = (
            capo_appsync.types.data_source_introspection_model_fields._deserialize_json(
                data["fields"]
            )
        )
    if data.get("primaryKey") is not None:
        import capo_appsync.types.data_source_introspection_model_index

        out["primary_key"] = (
            capo_appsync.types.data_source_introspection_model_index._deserialize_json(
                data["primaryKey"]
            )
        )
    if data.get("indexes") is not None:
        import capo_appsync.types.data_source_introspection_model_indexes

        out["indexes"] = (
            capo_appsync.types.data_source_introspection_model_indexes._deserialize_json(
                data["indexes"]
            )
        )
    if data.get("sdl") is not None:
        out["sdl"] = data["sdl"]
    return out

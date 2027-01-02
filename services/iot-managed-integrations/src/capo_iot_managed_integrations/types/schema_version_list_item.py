"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#SchemaVersionListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.schema_id
    import capo_iot_managed_integrations.types.schema_version_description
    import capo_iot_managed_integrations.types.schema_version_namespace_name
    import capo_iot_managed_integrations.types.schema_version_type
    import capo_iot_managed_integrations.types.schema_version_version
    import capo_iot_managed_integrations.types.schema_version_visibility


class SchemaVersionListItem(TypedDict, closed=True):
    schema_id: NotRequired["capo_iot_managed_integrations.types.schema_id.SchemaId"]
    """<p>The identifier of the schema version.</p>"""
    type: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_type.SchemaVersionType"
    ]
    """<p>The type of schema version.</p>"""
    description: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_description.SchemaVersionDescription"
    ]
    """<p>A description of the schema version.</p>"""
    namespace: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_namespace_name.SchemaVersionNamespaceName"
    ]
    """<p>The name of the schema version.</p>"""
    semantic_version: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_version.SchemaVersionVersion"
    ]
    """<p>The schema version. If this is left blank, it defaults to the latest version.</p>"""
    visibility: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_visibility.SchemaVersionVisibility"
    ]
    """<p>The visibility of the schema version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SchemaVersionListItem:
    out: SchemaVersionListItem = {}  # type: ignore[typeddict-item]
    if data.get("SchemaId") is not None:
        out["schema_id"] = data["SchemaId"]
    if data.get("Type") is not None:
        import capo_iot_managed_integrations.types.schema_version_type

        out["type"] = (
            capo_iot_managed_integrations.types.schema_version_type._deserialize_json(
                data["Type"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("SemanticVersion") is not None:
        out["semantic_version"] = data["SemanticVersion"]
    if data.get("Visibility") is not None:
        import capo_iot_managed_integrations.types.schema_version_visibility

        out["visibility"] = (
            capo_iot_managed_integrations.types.schema_version_visibility._deserialize_json(
                data["Visibility"]
            )
        )
    return out

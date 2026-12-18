"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListSchemaVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.max_results
    import capo_iot_managed_integrations.types.next_token
    import capo_iot_managed_integrations.types.schema_id
    import capo_iot_managed_integrations.types.schema_version_namespace_name
    import capo_iot_managed_integrations.types.schema_version_type
    import capo_iot_managed_integrations.types.schema_version_version
    import capo_iot_managed_integrations.types.schema_version_visibility


class ListSchemaVersionsRequest(TypedDict, closed=True):
    type: "capo_iot_managed_integrations.types.schema_version_type.SchemaVersionType"
    """<p>Filter on the type of schema version.</p>"""
    max_results: NotRequired[
        "capo_iot_managed_integrations.types.max_results.MaxResults"
    ]
    """<p>The maximum number of results to return at one time.</p>"""
    next_token: NotRequired["capo_iot_managed_integrations.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results.</p>"""
    schema_id: NotRequired["capo_iot_managed_integrations.types.schema_id.SchemaId"]
    """<p>Filter on the id of the schema version.</p>"""
    namespace: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_namespace_name.SchemaVersionNamespaceName"
    ]
    """<p>Filter on the name of the schema version.</p>"""
    visibility: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_visibility.SchemaVersionVisibility"
    ]
    """<p>The visibility of the schema version.</p>"""
    semantic_version: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_version.SchemaVersionVersion"
    ]
    """<p>The schema version. If this is left blank, it defaults to the latest version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSchemaVersionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSchemaVersionsRequest:
    out: ListSchemaVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_iot_managed_integrations.types.schema_version_type

        out["type"] = (
            capo_iot_managed_integrations.types.schema_version_type.deserialize_json(
                data["Type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_iot_managed_integrations.types.schema_version_type.SchemaVersionType",
            "",
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("SchemaId") is not None:
        out["schema_id"] = data["SchemaId"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("Visibility") is not None:
        import capo_iot_managed_integrations.types.schema_version_visibility

        out["visibility"] = (
            capo_iot_managed_integrations.types.schema_version_visibility.deserialize_json(
                data["Visibility"]
            )
        )
    if data.get("SemanticVersion") is not None:
        out["semantic_version"] = data["SemanticVersion"]
    return out

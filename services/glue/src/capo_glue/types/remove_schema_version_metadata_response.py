"""Generated from Smithy shape ``com.amazonaws.glue#RemoveSchemaVersionMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.latest_schema_version_boolean
    import capo_glue.types.metadata_key_string
    import capo_glue.types.metadata_value_string
    import capo_glue.types.schema_registry_name_string
    import capo_glue.types.schema_version_id_string
    import capo_glue.types.version_long_number


class RemoveSchemaVersionMetadataResponse(TypedDict, closed=True):
    schema_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the schema.</p>"""
    schema_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the schema.</p>"""
    registry_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the registry.</p>"""
    latest_version: (
        "capo_glue.types.latest_schema_version_boolean.LatestSchemaVersionBoolean"
    )
    """<p>The latest version of the schema.</p>"""
    version_number: NotRequired["capo_glue.types.version_long_number.VersionLongNumber"]
    """<p>The version number of the schema.</p>"""
    schema_version_id: NotRequired[
        "capo_glue.types.schema_version_id_string.SchemaVersionIdString"
    ]
    """<p>The version ID for the schema version.</p>"""
    metadata_key: NotRequired["capo_glue.types.metadata_key_string.MetadataKeyString"]
    """<p>The metadata key.</p>"""
    metadata_value: NotRequired[
        "capo_glue.types.metadata_value_string.MetadataValueString"
    ]
    """<p>The value of the metadata key.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RemoveSchemaVersionMetadataResponse:
    out: RemoveSchemaVersionMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    if data.get("LatestVersion") is not None:
        out["latest_version"] = data["LatestVersion"]
    else:
        out["latest_version"] = False
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    if data.get("SchemaVersionId") is not None:
        out["schema_version_id"] = data["SchemaVersionId"]
    if data.get("MetadataKey") is not None:
        out["metadata_key"] = data["MetadataKey"]
    if data.get("MetadataValue") is not None:
        out["metadata_value"] = data["MetadataValue"]
    return out

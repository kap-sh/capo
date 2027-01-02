"""Generated from Smithy shape ``com.amazonaws.glue#CreateSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.compatibility
    import capo_glue.types.data_format
    import capo_glue.types.description_string
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.schema_checkpoint_number
    import capo_glue.types.schema_registry_name_string
    import capo_glue.types.schema_status
    import capo_glue.types.schema_version_id_string
    import capo_glue.types.schema_version_status
    import capo_glue.types.tags_map
    import capo_glue.types.version_long_number


class CreateSchemaResponse(TypedDict, closed=True):
    registry_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the registry.</p>"""
    registry_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the registry.</p>"""
    schema_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the schema.</p>"""
    schema_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the schema.</p>"""
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>A description of the schema if specified when created.</p>"""
    data_format: NotRequired["capo_glue.types.data_format.DataFormat"]
    """<p>The data format of the schema definition. Currently <code>AVRO</code>, <code>JSON</code> and <code>PROTOBUF</code> are supported.</p>"""
    compatibility: NotRequired["capo_glue.types.compatibility.Compatibility"]
    """<p>The schema compatibility mode.</p>"""
    schema_checkpoint: NotRequired[
        "capo_glue.types.schema_checkpoint_number.SchemaCheckpointNumber"
    ]
    """<p>The version number of the checkpoint (the last time the compatibility mode was changed).</p>"""
    latest_schema_version: NotRequired[
        "capo_glue.types.version_long_number.VersionLongNumber"
    ]
    """<p>The latest version of the schema associated with the returned schema definition.</p>"""
    next_schema_version: NotRequired[
        "capo_glue.types.version_long_number.VersionLongNumber"
    ]
    """<p>The next version of the schema associated with the returned schema definition.</p>"""
    schema_status: NotRequired["capo_glue.types.schema_status.SchemaStatus"]
    """<p>The status of the schema. </p>"""
    tags: NotRequired["capo_glue.types.tags_map.TagsMap"]
    """<p>The tags for the schema.</p>"""
    schema_version_id: NotRequired[
        "capo_glue.types.schema_version_id_string.SchemaVersionIdString"
    ]
    """<p>The unique identifier of the first schema version.</p>"""
    schema_version_status: NotRequired[
        "capo_glue.types.schema_version_status.SchemaVersionStatus"
    ]
    """<p>The status of the first schema version created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSchemaResponse:
    out: CreateSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    if data.get("RegistryArn") is not None:
        out["registry_arn"] = data["RegistryArn"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DataFormat") is not None:
        import capo_glue.types.data_format

        out["data_format"] = capo_glue.types.data_format._deserialize_aws_json_1_1(
            data["DataFormat"]
        )
    if data.get("Compatibility") is not None:
        import capo_glue.types.compatibility

        out["compatibility"] = capo_glue.types.compatibility._deserialize_aws_json_1_1(
            data["Compatibility"]
        )
    if data.get("SchemaCheckpoint") is not None:
        out["schema_checkpoint"] = data["SchemaCheckpoint"]
    if data.get("LatestSchemaVersion") is not None:
        out["latest_schema_version"] = data["LatestSchemaVersion"]
    if data.get("NextSchemaVersion") is not None:
        out["next_schema_version"] = data["NextSchemaVersion"]
    if data.get("SchemaStatus") is not None:
        import capo_glue.types.schema_status

        out["schema_status"] = capo_glue.types.schema_status._deserialize_aws_json_1_1(
            data["SchemaStatus"]
        )
    if data.get("Tags") is not None:
        import capo_glue.types.tags_map

        out["tags"] = capo_glue.types.tags_map._deserialize_aws_json_1_1(data["Tags"])
    if data.get("SchemaVersionId") is not None:
        out["schema_version_id"] = data["SchemaVersionId"]
    if data.get("SchemaVersionStatus") is not None:
        import capo_glue.types.schema_version_status

        out["schema_version_status"] = (
            capo_glue.types.schema_version_status._deserialize_aws_json_1_1(
                data["SchemaVersionStatus"]
            )
        )
    return out

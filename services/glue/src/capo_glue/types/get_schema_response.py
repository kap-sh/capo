"""Generated from Smithy shape ``com.amazonaws.glue#GetSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.compatibility
    import capo_glue.types.created_timestamp
    import capo_glue.types.data_format
    import capo_glue.types.description_string
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.schema_checkpoint_number
    import capo_glue.types.schema_registry_name_string
    import capo_glue.types.schema_status
    import capo_glue.types.updated_timestamp
    import capo_glue.types.version_long_number


class GetSchemaResponse(TypedDict, closed=True):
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
    """<p>A description of schema if specified when created</p>"""
    data_format: NotRequired["capo_glue.types.data_format.DataFormat"]
    """<p>The data format of the schema definition. Currently <code>AVRO</code>, <code>JSON</code> and <code>PROTOBUF</code> are supported.</p>"""
    compatibility: NotRequired["capo_glue.types.compatibility.Compatibility"]
    """<p>The compatibility mode of the schema.</p>"""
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
    """<p>The status of the schema.</p>"""
    created_time: NotRequired["capo_glue.types.created_timestamp.CreatedTimestamp"]
    """<p>The date and time the schema was created.</p>"""
    updated_time: NotRequired["capo_glue.types.updated_timestamp.UpdatedTimestamp"]
    """<p>The date and time the schema was updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSchemaResponse:
    out: GetSchemaResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("CreatedTime") is not None:
        out["created_time"] = data["CreatedTime"]
    if data.get("UpdatedTime") is not None:
        out["updated_time"] = data["UpdatedTime"]
    return out

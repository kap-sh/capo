"""Generated from Smithy shape ``com.amazonaws.glue#GetSchemaVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.created_timestamp
    import capo_glue.types.data_format
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.schema_definition_string
    import capo_glue.types.schema_version_id_string
    import capo_glue.types.schema_version_status
    import capo_glue.types.version_long_number


class GetSchemaVersionResponse(TypedDict, closed=True):
    schema_version_id: NotRequired[
        "capo_glue.types.schema_version_id_string.SchemaVersionIdString"
    ]
    """<p>The <code>SchemaVersionId</code> of the schema version.</p>"""
    schema_definition: NotRequired[
        "capo_glue.types.schema_definition_string.SchemaDefinitionString"
    ]
    """<p>The schema definition for the schema ID.</p>"""
    data_format: NotRequired["capo_glue.types.data_format.DataFormat"]
    """<p>The data format of the schema definition. Currently <code>AVRO</code>, <code>JSON</code> and <code>PROTOBUF</code> are supported.</p>"""
    schema_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the schema.</p>"""
    version_number: NotRequired["capo_glue.types.version_long_number.VersionLongNumber"]
    """<p>The version number of the schema.</p>"""
    status: NotRequired["capo_glue.types.schema_version_status.SchemaVersionStatus"]
    """<p>The status of the schema version. </p>"""
    created_time: NotRequired["capo_glue.types.created_timestamp.CreatedTimestamp"]
    """<p>The date and time the schema version was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSchemaVersionResponse:
    out: GetSchemaVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaVersionId") is not None:
        out["schema_version_id"] = data["SchemaVersionId"]
    if data.get("SchemaDefinition") is not None:
        out["schema_definition"] = data["SchemaDefinition"]
    if data.get("DataFormat") is not None:
        import capo_glue.types.data_format

        out["data_format"] = capo_glue.types.data_format._deserialize_aws_json_1_1(
            data["DataFormat"]
        )
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("VersionNumber") is not None:
        out["version_number"] = data["VersionNumber"]
    if data.get("Status") is not None:
        import capo_glue.types.schema_version_status

        out["status"] = capo_glue.types.schema_version_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("CreatedTime") is not None:
        out["created_time"] = data["CreatedTime"]
    return out

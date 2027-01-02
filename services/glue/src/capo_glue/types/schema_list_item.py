"""Generated from Smithy shape ``com.amazonaws.glue#SchemaListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.created_timestamp
    import capo_glue.types.description_string
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.schema_registry_name_string
    import capo_glue.types.schema_status
    import capo_glue.types.updated_timestamp


class SchemaListItem(TypedDict, closed=True):
    registry_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>the name of the registry where the schema resides.</p>"""
    schema_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the schema.</p>"""
    schema_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) for the schema.</p>"""
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>A description for the schema.</p>"""
    schema_status: NotRequired["capo_glue.types.schema_status.SchemaStatus"]
    """<p>The status of the schema.</p>"""
    created_time: NotRequired["capo_glue.types.created_timestamp.CreatedTimestamp"]
    """<p>The date and time that a schema was created.</p>"""
    updated_time: NotRequired["capo_glue.types.updated_timestamp.UpdatedTimestamp"]
    """<p>The date and time that a schema was updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SchemaListItem:
    out: SchemaListItem = {}  # type: ignore[typeddict-item]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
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

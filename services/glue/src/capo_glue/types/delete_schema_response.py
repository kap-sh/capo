"""Generated from Smithy shape ``com.amazonaws.glue#DeleteSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.schema_registry_name_string
    import capo_glue.types.schema_status


class DeleteSchemaResponse(TypedDict, closed=True):
    schema_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the schema being deleted.</p>"""
    schema_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the schema being deleted.</p>"""
    status: NotRequired["capo_glue.types.schema_status.SchemaStatus"]
    """<p>The status of the schema.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteSchemaResponse:
    out: DeleteSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("Status") is not None:
        import capo_glue.types.schema_status

        out["status"] = capo_glue.types.schema_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out

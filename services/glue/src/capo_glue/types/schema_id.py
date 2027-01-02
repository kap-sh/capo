"""Generated from Smithy shape ``com.amazonaws.glue#SchemaId``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.schema_registry_name_string


class SchemaId(TypedDict, closed=True):
    schema_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the schema. One of <code>SchemaArn</code> or <code>SchemaName</code> has to be provided.</p>"""
    schema_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the schema. One of <code>SchemaArn</code> or <code>SchemaName</code> has to be provided.</p>"""
    registry_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the schema registry that contains the schema.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SchemaId) -> dict:
    out: dict = {}
    if "schema_arn" in value:
        out["SchemaArn"] = value["schema_arn"]
    if "schema_name" in value:
        out["SchemaName"] = value["schema_name"]
    if "registry_name" in value:
        out["RegistryName"] = value["registry_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SchemaId:
    out: SchemaId = {}  # type: ignore[typeddict-item]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    return out

"""Generated from Smithy shape ``com.amazonaws.glue#GetSchemaByDefinitionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.schema_definition_string
    import capo_glue.types.schema_id


class GetSchemaByDefinitionInput(TypedDict, closed=True):
    schema_id: "capo_glue.types.schema_id.SchemaId"
    """<p>This is a wrapper structure to contain schema identity fields. The structure contains:</p> <ul> <li> <p>SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. One of <code>SchemaArn</code> or <code>SchemaName</code> has to be provided.</p> </li> <li> <p>SchemaId$SchemaName: The name of the schema. One of <code>SchemaArn</code> or <code>SchemaName</code> has to be provided.</p> </li> </ul>"""
    schema_definition: "capo_glue.types.schema_definition_string.SchemaDefinitionString"
    """<p>The definition of the schema for which schema details are required.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetSchemaByDefinitionInput) -> dict:
    out: dict = {}
    import capo_glue.types.schema_id

    out["SchemaId"] = capo_glue.types.schema_id._serialize_aws_json_1_1(
        value["schema_id"]
    )
    out["SchemaDefinition"] = value["schema_definition"]
    return out

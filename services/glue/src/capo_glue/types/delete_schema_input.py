"""Generated from Smithy shape ``com.amazonaws.glue#DeleteSchemaInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.schema_id


class DeleteSchemaInput(TypedDict, closed=True):
    schema_id: "capo_glue.types.schema_id.SchemaId"
    """<p>This is a wrapper structure that may contain the schema name and Amazon Resource Name (ARN).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSchemaInput) -> dict:
    out: dict = {}
    import capo_glue.types.schema_id

    out["SchemaId"] = capo_glue.types.schema_id._serialize_aws_json_1_1(
        value["schema_id"]
    )
    return out

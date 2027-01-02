"""Generated from Smithy shape ``com.amazonaws.glue#GetSchemaVersionsDiffInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.schema_diff_type
    import capo_glue.types.schema_id
    import capo_glue.types.schema_version_number


class GetSchemaVersionsDiffInput(TypedDict, closed=True):
    schema_id: "capo_glue.types.schema_id.SchemaId"
    """<p>This is a wrapper structure to contain schema identity fields. The structure contains:</p> <ul> <li> <p>SchemaId$SchemaArn: The Amazon Resource Name (ARN) of the schema. One of <code>SchemaArn</code> or <code>SchemaName</code> has to be provided.</p> </li> <li> <p>SchemaId$SchemaName: The name of the schema. One of <code>SchemaArn</code> or <code>SchemaName</code> has to be provided.</p> </li> </ul>"""
    first_schema_version_number: (
        "capo_glue.types.schema_version_number.SchemaVersionNumber"
    )
    """<p>The first of the two schema versions to be compared.</p>"""
    second_schema_version_number: (
        "capo_glue.types.schema_version_number.SchemaVersionNumber"
    )
    """<p>The second of the two schema versions to be compared.</p>"""
    schema_diff_type: "capo_glue.types.schema_diff_type.SchemaDiffType"
    """<p>Refers to <code>SYNTAX_DIFF</code>, which is the currently supported diff type.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetSchemaVersionsDiffInput) -> dict:
    out: dict = {}
    import capo_glue.types.schema_id

    out["SchemaId"] = capo_glue.types.schema_id._serialize_aws_json_1_1(
        value["schema_id"]
    )
    import capo_glue.types.schema_version_number

    out["FirstSchemaVersionNumber"] = (
        capo_glue.types.schema_version_number._serialize_aws_json_1_1(
            value["first_schema_version_number"]
        )
    )
    import capo_glue.types.schema_version_number

    out["SecondSchemaVersionNumber"] = (
        capo_glue.types.schema_version_number._serialize_aws_json_1_1(
            value["second_schema_version_number"]
        )
    )
    import capo_glue.types.schema_diff_type

    out["SchemaDiffType"] = capo_glue.types.schema_diff_type._serialize_aws_json_1_1(
        value["schema_diff_type"]
    )
    return out

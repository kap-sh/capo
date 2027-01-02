"""Generated from Smithy shape ``com.amazonaws.glue#RemoveSchemaVersionMetadataInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.metadata_key_value_pair
    import capo_glue.types.schema_id
    import capo_glue.types.schema_version_id_string
    import capo_glue.types.schema_version_number


class RemoveSchemaVersionMetadataInput(TypedDict, closed=True):
    schema_id: NotRequired["capo_glue.types.schema_id.SchemaId"]
    """<p>A wrapper structure that may contain the schema name and Amazon Resource Name (ARN).</p>"""
    schema_version_number: NotRequired[
        "capo_glue.types.schema_version_number.SchemaVersionNumber"
    ]
    """<p>The version number of the schema.</p>"""
    schema_version_id: NotRequired[
        "capo_glue.types.schema_version_id_string.SchemaVersionIdString"
    ]
    """<p>The unique version ID of the schema version.</p>"""
    metadata_key_value: "capo_glue.types.metadata_key_value_pair.MetadataKeyValuePair"
    """<p>The value of the metadata key.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveSchemaVersionMetadataInput) -> dict:
    out: dict = {}
    if "schema_id" in value:
        import capo_glue.types.schema_id

        out["SchemaId"] = capo_glue.types.schema_id._serialize_aws_json_1_1(
            value["schema_id"]
        )
    if "schema_version_number" in value:
        import capo_glue.types.schema_version_number

        out["SchemaVersionNumber"] = (
            capo_glue.types.schema_version_number._serialize_aws_json_1_1(
                value["schema_version_number"]
            )
        )
    if "schema_version_id" in value:
        out["SchemaVersionId"] = value["schema_version_id"]
    import capo_glue.types.metadata_key_value_pair

    out["MetadataKeyValue"] = (
        capo_glue.types.metadata_key_value_pair._serialize_aws_json_1_1(
            value["metadata_key_value"]
        )
    )
    return out

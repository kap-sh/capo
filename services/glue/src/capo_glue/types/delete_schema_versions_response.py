"""Generated from Smithy shape ``com.amazonaws.glue#DeleteSchemaVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.schema_version_error_list


class DeleteSchemaVersionsResponse(TypedDict, closed=True):
    schema_version_errors: NotRequired[
        "capo_glue.types.schema_version_error_list.SchemaVersionErrorList"
    ]
    """<p>A list of <code>SchemaVersionErrorItem</code> objects, each containing an error and schema version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteSchemaVersionsResponse:
    out: DeleteSchemaVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaVersionErrors") is not None:
        import capo_glue.types.schema_version_error_list

        out["schema_version_errors"] = (
            capo_glue.types.schema_version_error_list._deserialize_aws_json_1_1(
                data["SchemaVersionErrors"]
            )
        )
    return out

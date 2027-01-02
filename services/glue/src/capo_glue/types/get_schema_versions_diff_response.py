"""Generated from Smithy shape ``com.amazonaws.glue#GetSchemaVersionsDiffResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.schema_definition_diff


class GetSchemaVersionsDiffResponse(TypedDict, closed=True):
    diff: NotRequired["capo_glue.types.schema_definition_diff.SchemaDefinitionDiff"]
    """<p>The difference between schemas as a string in JsonPatch format.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSchemaVersionsDiffResponse:
    out: GetSchemaVersionsDiffResponse = {}  # type: ignore[typeddict-item]
    if data.get("Diff") is not None:
        out["diff"] = data["Diff"]
    return out

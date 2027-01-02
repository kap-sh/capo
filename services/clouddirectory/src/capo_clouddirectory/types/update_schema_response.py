"""Generated from Smithy shape ``com.amazonaws.clouddirectory#UpdateSchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn


class UpdateSchemaResponse(TypedDict, closed=True):
    schema_arn: NotRequired["capo_clouddirectory.types.arn.Arn"]
    """<p>The ARN that is associated with the updated schema. For more information, see <a>arns</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSchemaResponse:
    out: UpdateSchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("SchemaArn") is not None:
        out["schema_arn"] = data["SchemaArn"]
    return out

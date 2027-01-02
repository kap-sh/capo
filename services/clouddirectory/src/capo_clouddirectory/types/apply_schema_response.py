"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ApplySchemaResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn


class ApplySchemaResponse(TypedDict, closed=True):
    applied_schema_arn: NotRequired["capo_clouddirectory.types.arn.Arn"]
    """<p>The applied schema ARN that is associated with the copied schema in the <a>Directory</a>. You can use this ARN to describe the schema information applied on this directory. For more information, see <a>arns</a>.</p>"""
    directory_arn: NotRequired["capo_clouddirectory.types.arn.Arn"]
    """<p>The ARN that is associated with the <a>Directory</a>. For more information, see <a>arns</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplySchemaResponse:
    out: ApplySchemaResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppliedSchemaArn") is not None:
        out["applied_schema_arn"] = data["AppliedSchemaArn"]
    if data.get("DirectoryArn") is not None:
        out["directory_arn"] = data["DirectoryArn"]
    return out

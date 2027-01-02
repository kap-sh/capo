"""Generated from Smithy shape ``com.amazonaws.clouddirectory#GetAppliedSchemaVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn


class GetAppliedSchemaVersionResponse(TypedDict, closed=True):
    applied_schema_arn: NotRequired["capo_clouddirectory.types.arn.Arn"]
    """<p>Current applied schema ARN, including the minor version in use if one was provided.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAppliedSchemaVersionResponse:
    out: GetAppliedSchemaVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppliedSchemaArn") is not None:
        out["applied_schema_arn"] = data["AppliedSchemaArn"]
    return out

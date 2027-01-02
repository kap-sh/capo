"""Generated from Smithy shape ``com.amazonaws.clouddirectory#PutSchemaFromJsonResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn


class PutSchemaFromJsonResponse(TypedDict, closed=True):
    arn: NotRequired["capo_clouddirectory.types.arn.Arn"]
    """<p>The ARN of the schema to update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutSchemaFromJsonResponse:
    out: PutSchemaFromJsonResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out

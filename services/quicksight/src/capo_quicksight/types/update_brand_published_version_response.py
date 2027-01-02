"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateBrandPublishedVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.string


class UpdateBrandPublishedVersionResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    version_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the published version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateBrandPublishedVersionResponse:
    out: UpdateBrandPublishedVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("VersionId") is not None:
        out["version_id"] = data["VersionId"]
    return out

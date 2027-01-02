"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAccountCustomPermissionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class UpdateAccountCustomPermissionResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAccountCustomPermissionResponse:
    out: UpdateAccountCustomPermissionResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = 0
    return out

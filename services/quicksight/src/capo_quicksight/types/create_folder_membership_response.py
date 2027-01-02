"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateFolderMembershipResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.folder_member
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class CreateFolderMembershipResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    folder_member: NotRequired["capo_quicksight.types.folder_member.FolderMember"]
    """<p>Information about the member in the folder.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFolderMembershipResponse:
    out: CreateFolderMembershipResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = 0
    if data.get("FolderMember") is not None:
        import capo_quicksight.types.folder_member

        out["folder_member"] = capo_quicksight.types.folder_member._deserialize_json(
            data["FolderMember"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out

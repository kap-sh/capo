"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#CreateGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service_data.types.directory_id
    import capo_directory_service_data.types.group_name
    import capo_directory_service_data.types.sid


class CreateGroupResult(TypedDict, closed=True):
    directory_id: NotRequired[
        "capo_directory_service_data.types.directory_id.DirectoryId"
    ]
    """<p> The identifier (ID) of the directory that's associated with the group. </p>"""
    sam_account_name: NotRequired[
        "capo_directory_service_data.types.group_name.GroupName"
    ]
    """<p> The name of the group. </p>"""
    sid: NotRequired["capo_directory_service_data.types.sid.SID"]
    """<p> The unique security identifier (SID) of the group. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateGroupResult:
    out: CreateGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("SAMAccountName") is not None:
        out["sam_account_name"] = data["SAMAccountName"]
    if data.get("SID") is not None:
        out["sid"] = data["SID"]
    return out

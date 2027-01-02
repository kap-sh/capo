"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadShareSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.permission_type
    import capo_wellarchitected.types.share_id
    import capo_wellarchitected.types.share_status
    import capo_wellarchitected.types.shared_with
    import capo_wellarchitected.types.status_message


class WorkloadShareSummary(TypedDict, closed=True):
    share_id: NotRequired["capo_wellarchitected.types.share_id.ShareId"]
    shared_with: NotRequired["capo_wellarchitected.types.shared_with.SharedWith"]
    permission_type: NotRequired[
        "capo_wellarchitected.types.permission_type.PermissionType"
    ]
    status: NotRequired["capo_wellarchitected.types.share_status.ShareStatus"]
    status_message: NotRequired[
        "capo_wellarchitected.types.status_message.StatusMessage"
    ]
    """<p>Optional message to compliment the Status field.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkloadShareSummary:
    out: WorkloadShareSummary = {}  # type: ignore[typeddict-item]
    if data.get("ShareId") is not None:
        out["share_id"] = data["ShareId"]
    if data.get("SharedWith") is not None:
        out["shared_with"] = data["SharedWith"]
    if data.get("PermissionType") is not None:
        import capo_wellarchitected.types.permission_type

        out["permission_type"] = (
            capo_wellarchitected.types.permission_type._deserialize_json(
                data["PermissionType"]
            )
        )
    if data.get("Status") is not None:
        import capo_wellarchitected.types.share_status

        out["status"] = capo_wellarchitected.types.share_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out

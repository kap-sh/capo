"""Generated from Smithy shape ``com.amazonaws.backup#GetBackupSelectionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.backup_selection
    import capo_backup.types.string
    import capo_backup.types.timestamp


class GetBackupSelectionOutput(TypedDict, closed=True):
    backup_selection: NotRequired["capo_backup.types.backup_selection.BackupSelection"]
    """<p>Specifies the body of a request to assign a set of resources to a backup plan.</p>"""
    selection_id: NotRequired["capo_backup.types.string.string"]
    """<p>Uniquely identifies the body of a request to assign a set of resources to a backup plan.</p>"""
    backup_plan_id: NotRequired["capo_backup.types.string.string"]
    """<p>Uniquely identifies a backup plan.</p>"""
    creation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time a backup selection is created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationDate</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    creator_request_id: NotRequired["capo_backup.types.string.string"]
    """<p>A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBackupSelectionOutput:
    out: GetBackupSelectionOutput = {}  # type: ignore[typeddict-item]
    if data.get("BackupSelection") is not None:
        import capo_backup.types.backup_selection

        out["backup_selection"] = capo_backup.types.backup_selection._deserialize_json(
            data["BackupSelection"]
        )
    if data.get("SelectionId") is not None:
        out["selection_id"] = data["SelectionId"]
    if data.get("BackupPlanId") is not None:
        out["backup_plan_id"] = data["BackupPlanId"]
    if data.get("CreationDate") is not None:
        import capo_backup.types.timestamp

        out["creation_date"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationDate"]
        )
    if data.get("CreatorRequestId") is not None:
        out["creator_request_id"] = data["CreatorRequestId"]
    return out

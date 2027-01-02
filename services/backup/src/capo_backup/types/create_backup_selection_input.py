"""Generated from Smithy shape ``com.amazonaws.backup#CreateBackupSelectionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.backup_selection
    import capo_backup.types.string


class CreateBackupSelectionInput(TypedDict, closed=True):
    backup_plan_id: "capo_backup.types.string.string"
    """<p>The ID of the backup plan.</p>"""
    backup_selection: "capo_backup.types.backup_selection.BackupSelection"
    """<p>The body of a request to assign a set of resources to a backup plan.</p>"""
    creator_request_id: NotRequired["capo_backup.types.string.string"]
    """<p>A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.</p> <p>If used, this parameter must contain 1 to 50 alphanumeric or '-_.' characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateBackupSelectionInput) -> dict:
    out: dict = {}
    import capo_backup.types.backup_selection

    out["BackupSelection"] = capo_backup.types.backup_selection._serialize_json(
        value["backup_selection"]
    )
    if "creator_request_id" in value:
        out["CreatorRequestId"] = value["creator_request_id"]
    return out

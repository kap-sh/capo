"""Generated from Smithy shape ``com.amazonaws.backup#DeleteBackupSelectionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.string


class DeleteBackupSelectionInput(TypedDict, closed=True):
    backup_plan_id: "capo_backup.types.string.string"
    """<p>Uniquely identifies a backup plan.</p>"""
    selection_id: "capo_backup.types.string.string"
    """<p>Uniquely identifies the body of a request to assign a set of resources to a backup plan.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteBackupSelectionInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteBackupSelectionInput:
    out: DeleteBackupSelectionInput = {}  # type: ignore[typeddict-item]
    if data.get("BackupPlanId") is not None:
        out["backup_plan_id"] = data["BackupPlanId"]
    else:
        out["backup_plan_id"] = ""
    if data.get("SelectionId") is not None:
        out["selection_id"] = data["SelectionId"]
    else:
        out["selection_id"] = ""
    return out

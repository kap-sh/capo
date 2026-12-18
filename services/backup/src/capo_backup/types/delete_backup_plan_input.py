"""Generated from Smithy shape ``com.amazonaws.backup#DeleteBackupPlanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.string


class DeleteBackupPlanInput(TypedDict, closed=True):
    backup_plan_id: "capo_backup.types.string.string"
    """<p>Uniquely identifies a backup plan.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteBackupPlanInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteBackupPlanInput:
    out: DeleteBackupPlanInput = {}  # type: ignore[typeddict-item]
    if data.get("BackupPlanId") is not None:
        out["backup_plan_id"] = data["BackupPlanId"]
    else:
        out["backup_plan_id"] = ""
    return out

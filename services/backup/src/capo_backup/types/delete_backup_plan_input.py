"""Generated from Smithy shape ``com.amazonaws.backup#DeleteBackupPlanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.string


class DeleteBackupPlanInput(TypedDict, closed=True):
    backup_plan_id: "capo_backup.types.string.string"
    """<p>Uniquely identifies a backup plan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteBackupPlanInput) -> dict:
    out: dict = {}
    return out

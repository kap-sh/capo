"""Generated from Smithy shape ``com.amazonaws.backup#ExportBackupPlanTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.string


class ExportBackupPlanTemplateInput(TypedDict, closed=True):
    backup_plan_id: "capo_backup.types.string.string"
    """<p>Uniquely identifies a backup plan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExportBackupPlanTemplateInput) -> dict:
    out: dict = {}
    return out

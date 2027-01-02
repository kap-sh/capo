"""Generated from Smithy shape ``com.amazonaws.backup#GetBackupPlanFromJSONInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup.types.string


class GetBackupPlanFromJSONInput(TypedDict, closed=True):
    backup_plan_template_json: "capo_backup.types.string.string"
    """<p>A customer-supplied backup plan document in JSON format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetBackupPlanFromJSONInput) -> dict:
    out: dict = {}
    out["BackupPlanTemplateJson"] = value["backup_plan_template_json"]
    return out

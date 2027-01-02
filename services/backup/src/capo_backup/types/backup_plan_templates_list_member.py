"""Generated from Smithy shape ``com.amazonaws.backup#BackupPlanTemplatesListMember``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.string


class BackupPlanTemplatesListMember(TypedDict, closed=True):
    backup_plan_template_id: NotRequired["capo_backup.types.string.string"]
    """<p>Uniquely identifies a stored backup plan template.</p>"""
    backup_plan_template_name: NotRequired["capo_backup.types.string.string"]
    """<p>The optional display name of a backup plan template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BackupPlanTemplatesListMember:
    out: BackupPlanTemplatesListMember = {}  # type: ignore[typeddict-item]
    if data.get("BackupPlanTemplateId") is not None:
        out["backup_plan_template_id"] = data["BackupPlanTemplateId"]
    if data.get("BackupPlanTemplateName") is not None:
        out["backup_plan_template_name"] = data["BackupPlanTemplateName"]
    return out

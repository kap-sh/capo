"""Generated from Smithy shape ``com.amazonaws.backup#GetBackupPlanFromJSONOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.backup_plan


class GetBackupPlanFromJSONOutput(TypedDict, closed=True):
    backup_plan: NotRequired["capo_backup.types.backup_plan.BackupPlan"]
    """<p>Specifies the body of a backup plan. Includes a <code>BackupPlanName</code> and one or more sets of <code>Rules</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBackupPlanFromJSONOutput:
    out: GetBackupPlanFromJSONOutput = {}  # type: ignore[typeddict-item]
    if data.get("BackupPlan") is not None:
        import capo_backup.types.backup_plan

        out["backup_plan"] = capo_backup.types.backup_plan._deserialize_json(
            data["BackupPlan"]
        )
    return out


def _redact_sensitive(value: GetBackupPlanFromJSONOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "backup_plan" in value:
        import capo_backup.types.backup_plan

        out["backup_plan"] = capo_backup.types.backup_plan._redact_sensitive(
            value["backup_plan"]
        )
    return out

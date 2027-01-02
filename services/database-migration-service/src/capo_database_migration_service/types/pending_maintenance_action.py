"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#PendingMaintenanceAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.t_stamp


class PendingMaintenanceAction(TypedDict, closed=True):
    action: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The type of pending maintenance action that is available for the resource.</p>"""
    auto_applied_after_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The date of the maintenance window when the action is to be applied. The maintenance action is applied to the resource during its first maintenance window after this date. If this date is specified, any <code>next-maintenance</code> opt-in requests are ignored.</p>"""
    forced_apply_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The date when the maintenance action will be automatically applied. The maintenance action is applied to the resource on this date regardless of the maintenance window for the resource. If this date is specified, any <code>immediate</code> opt-in requests are ignored.</p>"""
    opt_in_status: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The type of opt-in request that has been received for the resource.</p>"""
    current_apply_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The effective date when the pending maintenance action will be applied to the resource. This date takes into account opt-in requests received from the <code>ApplyPendingMaintenanceAction</code> API operation, and also the <code>AutoAppliedAfterDate</code> and <code>ForcedApplyDate</code> parameter values. This value is blank if an opt-in request has not been received and nothing has been specified for <code>AutoAppliedAfterDate</code> or <code>ForcedApplyDate</code>.</p>"""
    description: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>A description providing more detail about the maintenance action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PendingMaintenanceAction:
    out: PendingMaintenanceAction = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    if data.get("AutoAppliedAfterDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["auto_applied_after_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["AutoAppliedAfterDate"]
            )
        )
    if data.get("ForcedApplyDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["forced_apply_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["ForcedApplyDate"]
            )
        )
    if data.get("OptInStatus") is not None:
        out["opt_in_status"] = data["OptInStatus"]
    if data.get("CurrentApplyDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["current_apply_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["CurrentApplyDate"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out

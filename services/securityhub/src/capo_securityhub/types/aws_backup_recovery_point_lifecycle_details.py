"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsBackupRecoveryPointLifecycleDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.long


class AwsBackupRecoveryPointLifecycleDetails(TypedDict, closed=True):
    delete_after_days: NotRequired["capo_securityhub.types.long.Long"]
    """<p>Specifies the number of days after creation that a recovery point is deleted. Must be greater than 90 days plus <code>MoveToColdStorageAfterDays</code>. </p>"""
    move_to_cold_storage_after_days: NotRequired["capo_securityhub.types.long.Long"]
    """<p>Specifies the number of days after creation that a recovery point is moved to cold storage. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsBackupRecoveryPointLifecycleDetails) -> dict:
    out: dict = {}
    if "delete_after_days" in value:
        out["DeleteAfterDays"] = value["delete_after_days"]
    if "move_to_cold_storage_after_days" in value:
        out["MoveToColdStorageAfterDays"] = value["move_to_cold_storage_after_days"]
    return out


def _deserialize_json(data: dict) -> AwsBackupRecoveryPointLifecycleDetails:
    out: AwsBackupRecoveryPointLifecycleDetails = {}  # type: ignore[typeddict-item]
    if data.get("DeleteAfterDays") is not None:
        out["delete_after_days"] = data["DeleteAfterDays"]
    if data.get("MoveToColdStorageAfterDays") is not None:
        out["move_to_cold_storage_after_days"] = data["MoveToColdStorageAfterDays"]
    return out

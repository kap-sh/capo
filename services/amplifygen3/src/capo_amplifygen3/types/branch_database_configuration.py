"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchDatabaseConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class BranchDatabaseConfiguration(TypedDict, closed=True):
    max_backend_capacity_units: NotRequired["int"]
    """<p>The maximum number of backend capacity units that the branch's database can scale to.</p>"""
    backup_retention_days: NotRequired["int"]
    """<p>The number of days that automated backups are kept.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BranchDatabaseConfiguration) -> dict:
    out: dict = {}
    if "max_backend_capacity_units" in value:
        out["MaxBackendCapacityUnits"] = value["max_backend_capacity_units"]
    if "backup_retention_days" in value:
        out["BackupRetentionDays"] = value["backup_retention_days"]
    return out


def deserialize_json(data: dict) -> BranchDatabaseConfiguration:
    out: BranchDatabaseConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("MaxBackendCapacityUnits") is not None:
        out["max_backend_capacity_units"] = data["MaxBackendCapacityUnits"]
    if data.get("BackupRetentionDays") is not None:
        out["backup_retention_days"] = data["BackupRetentionDays"]
    return out

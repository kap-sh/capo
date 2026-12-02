"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DatabaseConfig``."""

from typing_extensions import NotRequired, TypedDict


class DatabaseConfig(TypedDict, closed=True):
    max_backend_capacity_units: NotRequired["int"]
    """<p>The maximum number of backend capacity units that the environment's database can scale to.</p>"""
    backup_retention_days: NotRequired["int"]
    """<p>The number of days that automated backups are kept. This is also how far back the environment's database can be restored.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DatabaseConfig) -> dict:
    out: dict = {}
    if "max_backend_capacity_units" in value:
        out["MaxBackendCapacityUnits"] = value["max_backend_capacity_units"]
    if "backup_retention_days" in value:
        out["BackupRetentionDays"] = value["backup_retention_days"]
    return out


def deserialize_json(data: dict) -> DatabaseConfig:
    out: DatabaseConfig = {}  # type: ignore[typeddict-item]
    if data.get("MaxBackendCapacityUnits") is not None:
        out["max_backend_capacity_units"] = data["MaxBackendCapacityUnits"]
    if data.get("BackupRetentionDays") is not None:
        out["backup_retention_days"] = data["BackupRetentionDays"]
    return out

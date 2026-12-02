"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchDatabaseUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class BranchDatabaseUsage(TypedDict, closed=True):
    storage_bytes: NotRequired["int"]
    """<p>The size of the database, in bytes. The database's storage limit applies to this size.</p>"""
    connections: NotRequired["int"]
    """<p>The number of sessions, including idle sessions, that were connected to the database at the time of SampledAt.</p>"""
    last_used_at: NotRequired["datetime.datetime"]
    """<p>The end of the most recent sampling window in which the database was used, either by a new connection or by load on an existing connection. The value is in ISO-8601 format.</p>"""
    sampled_at: NotRequired["datetime.datetime"]
    """<p>The end of the most recent sampling window in which one of these values changed. For a branch with steady usage, this time can be old even though the values are current. The value is in ISO-8601 format.</p>"""
    monthly_backend_capacity_unit_hours: NotRequired["float"]
    """<p>The backend capacity unit hours (BCU-hours) that the branch's database used in the current calendar month (UTC). This value is the branch's share of the backend's MonthlyBackendCapacityUnitHours and is counted the same way. The value is 0 when the database used none this month, resets to 0 at 00:00 UTC on the first day of each month, and lags actual use by about one hour. It is absent when the value can't be read.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BranchDatabaseUsage) -> dict:
    out: dict = {}
    if "storage_bytes" in value:
        out["StorageBytes"] = value["storage_bytes"]
    if "connections" in value:
        out["Connections"] = value["connections"]
    if "last_used_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["LastUsedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["last_used_at"]
        )
    if "sampled_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["SampledAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["sampled_at"]
        )
    if "monthly_backend_capacity_unit_hours" in value:
        out["MonthlyBackendCapacityUnitHours"] = (
            "NaN"
            if value["monthly_backend_capacity_unit_hours"]
            != value["monthly_backend_capacity_unit_hours"]
            else "Infinity"
            if value["monthly_backend_capacity_unit_hours"] == float("inf")
            else "-Infinity"
            if value["monthly_backend_capacity_unit_hours"] == float("-inf")
            else value["monthly_backend_capacity_unit_hours"]
        )
    return out


def deserialize_json(data: dict) -> BranchDatabaseUsage:
    out: BranchDatabaseUsage = {}  # type: ignore[typeddict-item]
    if data.get("StorageBytes") is not None:
        out["storage_bytes"] = data["StorageBytes"]
    if data.get("Connections") is not None:
        out["connections"] = data["Connections"]
    if data.get("LastUsedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["last_used_at"] = (
            capo_amplifygen3.types._prelude.timestamp.deserialize_json(
                data["LastUsedAt"]
            )
        )
    if data.get("SampledAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["sampled_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["SampledAt"]
        )
    if data.get("MonthlyBackendCapacityUnitHours") is not None:
        out["monthly_backend_capacity_unit_hours"] = float(
            data["MonthlyBackendCapacityUnitHours"]
        )
    return out

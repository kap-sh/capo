"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BackendDatabaseUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class BackendDatabaseUsage(TypedDict, closed=True):
    last_used_at: NotRequired["datetime.datetime"]
    """<p>The time at which any of the backend's databases was last used, either by a new connection or by load on an existing connection. An open idle connection doesn't count as use. The value lags by a few minutes and is in ISO-8601 format. Absent when it isn't reported.</p>"""
    monthly_backend_capacity_unit_hours: NotRequired["float"]
    """<p>The backend capacity unit hours (BCU-hours) that the backend's databases used in the current calendar month (UTC), across all branches. The value is 0 when the databases used none this month, resets to 0 at 00:00 UTC on the first day of each month, and lags actual use by about one hour. Only the Basic plan has a per-backend allowance that this value is compared with.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BackendDatabaseUsage) -> dict:
    out: dict = {}
    if "last_used_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["LastUsedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["last_used_at"]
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


def deserialize_json(data: dict) -> BackendDatabaseUsage:
    out: BackendDatabaseUsage = {}  # type: ignore[typeddict-item]
    if data.get("LastUsedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["last_used_at"] = (
            capo_amplifygen3.types._prelude.timestamp.deserialize_json(
                data["LastUsedAt"]
            )
        )
    if data.get("MonthlyBackendCapacityUnitHours") is not None:
        out["monthly_backend_capacity_unit_hours"] = float(
            data["MonthlyBackendCapacityUnitHours"]
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateFileCacheLustreConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.weekly_time


class UpdateFileCacheLustreConfiguration(TypedDict, closed=True):
    weekly_maintenance_start_time: NotRequired["capo_fsx.types.weekly_time.WeeklyTime"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateFileCacheLustreConfiguration) -> dict:
    out: dict = {}
    if "weekly_maintenance_start_time" in value:
        out["WeeklyMaintenanceStartTime"] = value["weekly_maintenance_start_time"]
    return out

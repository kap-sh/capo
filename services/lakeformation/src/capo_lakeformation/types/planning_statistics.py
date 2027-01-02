"""Generated from Smithy shape ``com.amazonaws.lakeformation#PlanningStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.number_of_bytes
    import capo_lakeformation.types.number_of_items
    import capo_lakeformation.types.number_of_milliseconds


class PlanningStatistics(TypedDict, closed=True):
    estimated_data_to_scan_bytes: (
        "capo_lakeformation.types.number_of_bytes.NumberOfBytes"
    )
    """<p>An estimate of the data that was scanned in bytes.</p>"""
    planning_time_millis: (
        "capo_lakeformation.types.number_of_milliseconds.NumberOfMilliseconds"
    )
    """<p>The time that it took to process the request.</p>"""
    queue_time_millis: (
        "capo_lakeformation.types.number_of_milliseconds.NumberOfMilliseconds"
    )
    """<p>The time the request was in queue to be processed.</p>"""
    work_units_generated_count: "capo_lakeformation.types.number_of_items.NumberOfItems"
    """<p>The number of work units generated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PlanningStatistics:
    out: PlanningStatistics = {}  # type: ignore[typeddict-item]
    if data.get("EstimatedDataToScanBytes") is not None:
        out["estimated_data_to_scan_bytes"] = data["EstimatedDataToScanBytes"]
    else:
        out["estimated_data_to_scan_bytes"] = 0
    if data.get("PlanningTimeMillis") is not None:
        out["planning_time_millis"] = data["PlanningTimeMillis"]
    else:
        out["planning_time_millis"] = 0
    if data.get("QueueTimeMillis") is not None:
        out["queue_time_millis"] = data["QueueTimeMillis"]
    else:
        out["queue_time_millis"] = 0
    if data.get("WorkUnitsGeneratedCount") is not None:
        out["work_units_generated_count"] = data["WorkUnitsGeneratedCount"]
    else:
        out["work_units_generated_count"] = 0
    return out

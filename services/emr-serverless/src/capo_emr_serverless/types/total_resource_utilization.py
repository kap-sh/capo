"""Generated from Smithy shape ``com.amazonaws.emrserverless#TotalResourceUtilization``."""

from typing_extensions import NotRequired, TypedDict


class TotalResourceUtilization(TypedDict, closed=True):
    v_cpu_hour: NotRequired["float"]
    """<p>The aggregated vCPU used per hour from the time job start executing till the time job is terminated.</p>"""
    memory_gb_hour: NotRequired["float"]
    """<p>The aggregated memory used per hour from the time job start executing till the time job is terminated.</p>"""
    storage_gb_hour: NotRequired["float"]
    """<p>The aggregated storage used per hour from the time job start executing till the time job is terminated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TotalResourceUtilization:
    out: TotalResourceUtilization = {}  # type: ignore[typeddict-item]
    if data.get("vCPUHour") is not None:
        out["v_cpu_hour"] = float(data["vCPUHour"])
    if data.get("memoryGBHour") is not None:
        out["memory_gb_hour"] = float(data["memoryGBHour"])
    if data.get("storageGBHour") is not None:
        out["storage_gb_hour"] = float(data["storageGBHour"])
    return out

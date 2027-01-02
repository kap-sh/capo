"""Generated from Smithy shape ``com.amazonaws.emrserverless#ResourceUtilization``."""

from typing_extensions import NotRequired, TypedDict


class ResourceUtilization(TypedDict, closed=True):
    v_cpu_hour: NotRequired["float"]
    """<p>The aggregated vCPU used per hour from the time the job starts executing until the job is terminated.</p>"""
    memory_gb_hour: NotRequired["float"]
    """<p>The aggregated memory used per hour from the time the job starts executing until the job is terminated.</p>"""
    storage_gb_hour: NotRequired["float"]
    """<p>The aggregated storage used per hour from the time the job starts executing until the job is terminated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceUtilization:
    out: ResourceUtilization = {}  # type: ignore[typeddict-item]
    if data.get("vCPUHour") is not None:
        out["v_cpu_hour"] = float(data["vCPUHour"])
    if data.get("memoryGBHour") is not None:
        out["memory_gb_hour"] = float(data["memoryGBHour"])
    if data.get("storageGBHour") is not None:
        out["storage_gb_hour"] = float(data["storageGBHour"])
    return out

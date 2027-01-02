"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#CpuOptions``."""

from typing_extensions import NotRequired, TypedDict


class CpuOptions(TypedDict, closed=True):
    core_count: NotRequired["int"]
    """<p>The number of cores that the CPU can use.</p>"""
    threads_per_core: NotRequired["int"]
    """<p>The number of threads per core in the CPU.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CpuOptions:
    out: CpuOptions = {}  # type: ignore[typeddict-item]
    if data.get("coreCount") is not None:
        out["core_count"] = data["coreCount"]
    if data.get("threadsPerCore") is not None:
        out["threads_per_core"] = data["threadsPerCore"]
    return out

"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#RecordsIngested``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.integer


class RecordsIngested(TypedDict, closed=True):
    total: "capo_timestream_write.types.integer.Integer"
    """<p>Total count of successfully ingested records.</p>"""
    memory_store: "capo_timestream_write.types.integer.Integer"
    """<p>Count of records ingested into the memory store.</p>"""
    magnetic_store: "capo_timestream_write.types.integer.Integer"
    """<p>Count of records ingested into the magnetic store.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RecordsIngested:
    out: RecordsIngested = {}  # type: ignore[typeddict-item]
    if data.get("Total") is not None:
        out["total"] = data["Total"]
    else:
        out["total"] = 0
    if data.get("MemoryStore") is not None:
        out["memory_store"] = data["MemoryStore"]
    else:
        out["memory_store"] = 0
    if data.get("MagneticStore") is not None:
        out["magnetic_store"] = data["MagneticStore"]
    else:
        out["magnetic_store"] = 0
    return out

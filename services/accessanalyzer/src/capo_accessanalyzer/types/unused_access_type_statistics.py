"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#UnusedAccessTypeStatistics``."""

from typing_extensions import NotRequired, TypedDict


class UnusedAccessTypeStatistics(TypedDict, closed=True):
    unused_access_type: NotRequired["str"]
    """<p>The type of unused access.</p>"""
    total: NotRequired["int"]
    """<p>The total number of findings for the specified unused access type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnusedAccessTypeStatistics:
    out: UnusedAccessTypeStatistics = {}  # type: ignore[typeddict-item]
    if data.get("unusedAccessType") is not None:
        out["unused_access_type"] = data["unusedAccessType"]
    if data.get("total") is not None:
        out["total"] = data["total"]
    return out

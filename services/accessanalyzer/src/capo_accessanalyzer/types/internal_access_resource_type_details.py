"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#InternalAccessResourceTypeDetails``."""

from typing_extensions import NotRequired, TypedDict


class InternalAccessResourceTypeDetails(TypedDict, closed=True):
    total_active_findings: NotRequired["int"]
    """<p>The total number of active findings for the resource type in the internal access analyzer.</p>"""
    total_resolved_findings: NotRequired["int"]
    """<p>The total number of resolved findings for the resource type in the internal access analyzer.</p>"""
    total_archived_findings: NotRequired["int"]
    """<p>The total number of archived findings for the resource type in the internal access analyzer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InternalAccessResourceTypeDetails:
    out: InternalAccessResourceTypeDetails = {}  # type: ignore[typeddict-item]
    if data.get("totalActiveFindings") is not None:
        out["total_active_findings"] = data["totalActiveFindings"]
    if data.get("totalResolvedFindings") is not None:
        out["total_resolved_findings"] = data["totalResolvedFindings"]
    if data.get("totalArchivedFindings") is not None:
        out["total_archived_findings"] = data["totalArchivedFindings"]
    return out

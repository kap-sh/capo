"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#FailureModeFindingResolutionRateDetails``."""

from typing_extensions import NotRequired, TypedDict


class FailureModeFindingResolutionRateDetails(TypedDict, closed=True):
    resolved_finding_count: NotRequired["int"]
    """<p>The number of resolved findings that the signal counted.</p>"""
    total_resolution_days: NotRequired["int"]
    """<p>The total number of days that your team took to resolve those findings.</p>"""
    open_finding_count: NotRequired["int"]
    """<p>The number of open findings that the signal counted.</p>"""
    total_open_days: NotRequired["int"]
    """<p>The total number of days that those findings have been open, counted when the score was calculated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FailureModeFindingResolutionRateDetails) -> dict:
    out: dict = {}
    if "resolved_finding_count" in value:
        out["resolvedFindingCount"] = value["resolved_finding_count"]
    if "total_resolution_days" in value:
        out["totalResolutionDays"] = value["total_resolution_days"]
    if "open_finding_count" in value:
        out["openFindingCount"] = value["open_finding_count"]
    if "total_open_days" in value:
        out["totalOpenDays"] = value["total_open_days"]
    return out


def deserialize_json(data: dict) -> FailureModeFindingResolutionRateDetails:
    out: FailureModeFindingResolutionRateDetails = {}  # type: ignore[typeddict-item]
    if data.get("resolvedFindingCount") is not None:
        out["resolved_finding_count"] = data["resolvedFindingCount"]
    if data.get("totalResolutionDays") is not None:
        out["total_resolution_days"] = data["totalResolutionDays"]
    if data.get("openFindingCount") is not None:
        out["open_finding_count"] = data["openFindingCount"]
    if data.get("totalOpenDays") is not None:
        out["total_open_days"] = data["totalOpenDays"]
    return out

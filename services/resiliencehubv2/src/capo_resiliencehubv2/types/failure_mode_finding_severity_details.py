"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#FailureModeFindingSeverityDetails``."""

from typing_extensions import NotRequired, TypedDict


class FailureModeFindingSeverityDetails(TypedDict, closed=True):
    open_high_finding_count: NotRequired["int"]
    """<p>The number of open high severity findings.</p>"""
    open_medium_finding_count: NotRequired["int"]
    """<p>The number of open medium severity findings.</p>"""
    open_low_finding_count: NotRequired["int"]
    """<p>The number of open low severity findings.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FailureModeFindingSeverityDetails) -> dict:
    out: dict = {}
    if "open_high_finding_count" in value:
        out["openHighFindingCount"] = value["open_high_finding_count"]
    if "open_medium_finding_count" in value:
        out["openMediumFindingCount"] = value["open_medium_finding_count"]
    if "open_low_finding_count" in value:
        out["openLowFindingCount"] = value["open_low_finding_count"]
    return out


def deserialize_json(data: dict) -> FailureModeFindingSeverityDetails:
    out: FailureModeFindingSeverityDetails = {}  # type: ignore[typeddict-item]
    if data.get("openHighFindingCount") is not None:
        out["open_high_finding_count"] = data["openHighFindingCount"]
    if data.get("openMediumFindingCount") is not None:
        out["open_medium_finding_count"] = data["openMediumFindingCount"]
    if data.get("openLowFindingCount") is not None:
        out["open_low_finding_count"] = data["openLowFindingCount"]
    return out

"""Generated from Smithy shape ``com.amazonaws.guardduty#HighestSeverityThreatDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.string


class HighestSeverityThreatDetails(TypedDict, closed=True):
    severity: NotRequired["capo_guardduty.types.string.String"]
    """<p>Severity level of the highest severity threat detected.</p>"""
    threat_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Threat name of the highest severity threat detected as part of the malware scan.</p>"""
    count: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Total number of infected files with the highest severity threat detected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HighestSeverityThreatDetails:
    out: HighestSeverityThreatDetails = {}  # type: ignore[typeddict-item]
    if data.get("severity") is not None:
        out["severity"] = data["severity"]
    if data.get("threatName") is not None:
        out["threat_name"] = data["threatName"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    return out

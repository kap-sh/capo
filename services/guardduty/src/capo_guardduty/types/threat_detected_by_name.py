"""Generated from Smithy shape ``com.amazonaws.guardduty#ThreatDetectedByName``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.boolean
    import capo_guardduty.types.integer
    import capo_guardduty.types.scan_threat_names


class ThreatDetectedByName(TypedDict, closed=True):
    item_count: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Total number of infected files identified.</p>"""
    unique_threat_name_count: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Total number of unique threats by name identified, as part of the malware scan.</p>"""
    shortened: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>Flag to determine if the finding contains every single infected file-path and/or every threat.</p>"""
    threat_names: NotRequired["capo_guardduty.types.scan_threat_names.ScanThreatNames"]
    """<p>List of identified threats with details, organized by threat name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThreatDetectedByName:
    out: ThreatDetectedByName = {}  # type: ignore[typeddict-item]
    if data.get("itemCount") is not None:
        out["item_count"] = data["itemCount"]
    if data.get("uniqueThreatNameCount") is not None:
        out["unique_threat_name_count"] = data["uniqueThreatNameCount"]
    if data.get("shortened") is not None:
        out["shortened"] = data["shortened"]
    if data.get("threatNames") is not None:
        import capo_guardduty.types.scan_threat_names

        out["threat_names"] = capo_guardduty.types.scan_threat_names._deserialize_json(
            data["threatNames"]
        )
    return out

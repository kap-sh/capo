"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanDetections``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.highest_severity_threat_details
    import capo_guardduty.types.scanned_item_count
    import capo_guardduty.types.threat_detected_by_name
    import capo_guardduty.types.threats_detected_item_count


class ScanDetections(TypedDict, closed=True):
    scanned_item_count: NotRequired[
        "capo_guardduty.types.scanned_item_count.ScannedItemCount"
    ]
    """<p>Total number of scanned files.</p>"""
    threats_detected_item_count: NotRequired[
        "capo_guardduty.types.threats_detected_item_count.ThreatsDetectedItemCount"
    ]
    """<p>Total number of infected files.</p>"""
    highest_severity_threat_details: NotRequired[
        "capo_guardduty.types.highest_severity_threat_details.HighestSeverityThreatDetails"
    ]
    """<p>Details of the highest severity threat detected during malware scan and number of infected files.</p>"""
    threat_detected_by_name: NotRequired[
        "capo_guardduty.types.threat_detected_by_name.ThreatDetectedByName"
    ]
    """<p>Contains details about identified threats organized by threat name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanDetections:
    out: ScanDetections = {}  # type: ignore[typeddict-item]
    if data.get("scannedItemCount") is not None:
        import capo_guardduty.types.scanned_item_count

        out["scanned_item_count"] = (
            capo_guardduty.types.scanned_item_count._deserialize_json(
                data["scannedItemCount"]
            )
        )
    if data.get("threatsDetectedItemCount") is not None:
        import capo_guardduty.types.threats_detected_item_count

        out["threats_detected_item_count"] = (
            capo_guardduty.types.threats_detected_item_count._deserialize_json(
                data["threatsDetectedItemCount"]
            )
        )
    if data.get("highestSeverityThreatDetails") is not None:
        import capo_guardduty.types.highest_severity_threat_details

        out["highest_severity_threat_details"] = (
            capo_guardduty.types.highest_severity_threat_details._deserialize_json(
                data["highestSeverityThreatDetails"]
            )
        )
    if data.get("threatDetectedByName") is not None:
        import capo_guardduty.types.threat_detected_by_name

        out["threat_detected_by_name"] = (
            capo_guardduty.types.threat_detected_by_name._deserialize_json(
                data["threatDetectedByName"]
            )
        )
    return out

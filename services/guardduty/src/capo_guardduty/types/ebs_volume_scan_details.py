"""Generated from Smithy shape ``com.amazonaws.guardduty#EbsVolumeScanDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.scan_detections
    import capo_guardduty.types.scan_type
    import capo_guardduty.types.sources
    import capo_guardduty.types.string
    import capo_guardduty.types.timestamp


class EbsVolumeScanDetails(TypedDict, closed=True):
    scan_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>Unique Id of the malware scan that generated the finding.</p>"""
    scan_started_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>Returns the start date and time of the malware scan.</p>"""
    scan_completed_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>Returns the completion date and time of the malware scan.</p>"""
    trigger_finding_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>GuardDuty finding ID that triggered a malware scan.</p>"""
    sources: NotRequired["capo_guardduty.types.sources.Sources"]
    """<p>Contains list of threat intelligence sources used to detect threats.</p>"""
    scan_detections: NotRequired["capo_guardduty.types.scan_detections.ScanDetections"]
    """<p>Contains a complete view providing malware scan result details.</p>"""
    scan_type: NotRequired["capo_guardduty.types.scan_type.ScanType"]
    """<p>Specifies the scan type that invoked the malware scan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EbsVolumeScanDetails:
    out: EbsVolumeScanDetails = {}  # type: ignore[typeddict-item]
    if data.get("scanId") is not None:
        out["scan_id"] = data["scanId"]
    if data.get("scanStartedAt") is not None:
        import capo_guardduty.types.timestamp

        out["scan_started_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["scanStartedAt"]
        )
    if data.get("scanCompletedAt") is not None:
        import capo_guardduty.types.timestamp

        out["scan_completed_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["scanCompletedAt"]
        )
    if data.get("triggerFindingId") is not None:
        out["trigger_finding_id"] = data["triggerFindingId"]
    if data.get("sources") is not None:
        import capo_guardduty.types.sources

        out["sources"] = capo_guardduty.types.sources._deserialize_json(data["sources"])
    if data.get("scanDetections") is not None:
        import capo_guardduty.types.scan_detections

        out["scan_detections"] = capo_guardduty.types.scan_detections._deserialize_json(
            data["scanDetections"]
        )
    if data.get("scanType") is not None:
        import capo_guardduty.types.scan_type

        out["scan_type"] = capo_guardduty.types.scan_type._deserialize_json(
            data["scanType"]
        )
    return out

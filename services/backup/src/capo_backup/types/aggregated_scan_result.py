"""Generated from Smithy shape ``com.amazonaws.backup#AggregatedScanResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.boolean
    import capo_backup.types.scan_findings
    import capo_backup.types.timestamp


class AggregatedScanResult(TypedDict, closed=True):
    failed_scan: NotRequired["capo_backup.types.boolean.Boolean"]
    """<p>A Boolean value indicating whether any of the aggregated scans failed.</p>"""
    findings: NotRequired["capo_backup.types.scan_findings.ScanFindings"]
    """<p>An array of findings discovered across all aggregated scans.</p>"""
    last_computed: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The timestamp when the aggregated scan result was last computed, in Unix format and Coordinated Universal Time (UTC).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AggregatedScanResult:
    out: AggregatedScanResult = {}  # type: ignore[typeddict-item]
    if data.get("FailedScan") is not None:
        out["failed_scan"] = data["FailedScan"]
    if data.get("Findings") is not None:
        import capo_backup.types.scan_findings

        out["findings"] = capo_backup.types.scan_findings._deserialize_json(
            data["Findings"]
        )
    if data.get("LastComputed") is not None:
        import capo_backup.types.timestamp

        out["last_computed"] = capo_backup.types.timestamp._deserialize_json(
            data["LastComputed"]
        )
    return out

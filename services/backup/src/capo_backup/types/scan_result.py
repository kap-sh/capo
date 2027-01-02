"""Generated from Smithy shape ``com.amazonaws.backup#ScanResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.malware_scanner
    import capo_backup.types.scan_findings
    import capo_backup.types.scan_job_state
    import capo_backup.types.timestamp


class ScanResult(TypedDict, closed=True):
    malware_scanner: NotRequired["capo_backup.types.malware_scanner.MalwareScanner"]
    """<p>The malware scanner used to perform the scan. Currently only <code>GUARDDUTY</code> is supported.</p>"""
    scan_job_state: NotRequired["capo_backup.types.scan_job_state.ScanJobState"]
    """<p>The final state of the scan job.</p> <p>Valid values: <code>COMPLETED</code> | <code>FAILED</code> | <code>CANCELED</code>.</p>"""
    last_scan_timestamp: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The timestamp of when the last scan was performed, in Unix format and Coordinated Universal Time (UTC).</p>"""
    findings: NotRequired["capo_backup.types.scan_findings.ScanFindings"]
    """<p>An array of findings discovered during the scan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanResult:
    out: ScanResult = {}  # type: ignore[typeddict-item]
    if data.get("MalwareScanner") is not None:
        import capo_backup.types.malware_scanner

        out["malware_scanner"] = capo_backup.types.malware_scanner._deserialize_json(
            data["MalwareScanner"]
        )
    if data.get("ScanJobState") is not None:
        import capo_backup.types.scan_job_state

        out["scan_job_state"] = capo_backup.types.scan_job_state._deserialize_json(
            data["ScanJobState"]
        )
    if data.get("LastScanTimestamp") is not None:
        import capo_backup.types.timestamp

        out["last_scan_timestamp"] = capo_backup.types.timestamp._deserialize_json(
            data["LastScanTimestamp"]
        )
    if data.get("Findings") is not None:
        import capo_backup.types.scan_findings

        out["findings"] = capo_backup.types.scan_findings._deserialize_json(
            data["Findings"]
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.backup#ScanJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.account_id
    import capo_backup.types.integer
    import capo_backup.types.malware_scanner
    import capo_backup.types.region
    import capo_backup.types.resource_type
    import capo_backup.types.scan_job_status
    import capo_backup.types.scan_result_status
    import capo_backup.types.timestamp


class ScanJobSummary(TypedDict, closed=True):
    region: NotRequired["capo_backup.types.region.Region"]
    """<p>The Amazon Web Services Region where the scan jobs were executed.</p>"""
    account_id: NotRequired["capo_backup.types.account_id.AccountId"]
    """<p>The account ID that owns the scan jobs included in this summary.</p>"""
    state: NotRequired["capo_backup.types.scan_job_status.ScanJobStatus"]
    """<p>The state of the scan jobs included in this summary.</p> <p>Valid values: <code>CREATED</code> | <code>RUNNING</code> | <code>COMPLETED</code> | <code>COMPLETED_WITH_ISSUES</code> | <code>FAILED</code> | <code>CANCELED</code>.</p>"""
    resource_type: NotRequired["capo_backup.types.resource_type.ResourceType"]
    """<p>The type of Amazon Web Services resource for the scan jobs included in this summary.</p>"""
    count: "capo_backup.types.integer.integer"
    """<p>The number of scan jobs that match the specified criteria.</p>"""
    start_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The value of time in number format of a job start time.</p> <p>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    end_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The value of time in number format of a job end time.</p> <p>This value is the time in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    malware_scanner: NotRequired["capo_backup.types.malware_scanner.MalwareScanner"]
    """<p>Specifies the malware scanner used during the scan job. Currently only supports <code>GUARDDUTY</code>.</p>"""
    scan_result_status: NotRequired[
        "capo_backup.types.scan_result_status.ScanResultStatus"
    ]
    """<p>The scan result status for the scan jobs included in this summary.</p> <p>Valid values: <code>THREATS_FOUND</code> | <code>NO_THREATS_FOUND</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScanJobSummary:
    out: ScanJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("State") is not None:
        import capo_backup.types.scan_job_status

        out["state"] = capo_backup.types.scan_job_status._deserialize_json(
            data["State"]
        )
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    if data.get("StartTime") is not None:
        import capo_backup.types.timestamp

        out["start_time"] = capo_backup.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_backup.types.timestamp

        out["end_time"] = capo_backup.types.timestamp._deserialize_json(data["EndTime"])
    if data.get("MalwareScanner") is not None:
        import capo_backup.types.malware_scanner

        out["malware_scanner"] = capo_backup.types.malware_scanner._deserialize_json(
            data["MalwareScanner"]
        )
    if data.get("ScanResultStatus") is not None:
        import capo_backup.types.scan_result_status

        out["scan_result_status"] = (
            capo_backup.types.scan_result_status._deserialize_json(
                data["ScanResultStatus"]
            )
        )
    return out

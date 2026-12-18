"""Generated from Smithy shape ``com.amazonaws.backup#ListScanJobSummariesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.account_id
    import capo_backup.types.aggregation_period
    import capo_backup.types.malware_scanner
    import capo_backup.types.max_results
    import capo_backup.types.resource_type
    import capo_backup.types.scan_job_status
    import capo_backup.types.scan_result_status
    import capo_backup.types.string


class ListScanJobSummariesInput(TypedDict, closed=True):
    account_id: NotRequired["capo_backup.types.account_id.AccountId"]
    """<p>Returns the job count for the specified account.</p> <p>If the request is sent from a member account or an account not part of Amazon Web Services Organizations, jobs within requestor's account will be returned.</p> <p>Root, admin, and delegated administrator accounts can use the value <code>ANY</code> to return job counts from every account in the organization.</p> <p> <code>AGGREGATE_ALL</code> aggregates job counts from all accounts within the authenticated organization, then returns the sum.</p>"""
    resource_type: NotRequired["capo_backup.types.resource_type.ResourceType"]
    """<p>Returns the job count for the specified resource type. Use request <code>GetSupportedResourceTypes</code> to obtain strings for supported resource types.</p> <p>The the value <code>ANY</code> returns count of all resource types.</p> <p> <code>AGGREGATE_ALL</code> aggregates job counts for all resource types and returns the sum.</p>"""
    malware_scanner: NotRequired["capo_backup.types.malware_scanner.MalwareScanner"]
    """<p>Returns only the scan jobs for the specified malware scanner. Currently the only MalwareScanner is <code>GUARDDUTY</code>. But the field also supports <code>ANY</code>, and <code>AGGREGATE_ALL</code>.</p>"""
    scan_result_status: NotRequired[
        "capo_backup.types.scan_result_status.ScanResultStatus"
    ]
    """<p>Returns only the scan jobs for the specified scan results.</p>"""
    state: NotRequired["capo_backup.types.scan_job_status.ScanJobStatus"]
    """<p>Returns only the scan jobs for the specified scanning job state.</p>"""
    aggregation_period: NotRequired[
        "capo_backup.types.aggregation_period.AggregationPeriod"
    ]
    """<p>The period for the returned results.</p> <ul> <li> <p> <code>ONE_DAY</code>The daily job count for the prior 1 day.</p> </li> <li> <p> <code>SEVEN_DAYS</code>The daily job count for the prior 7 days.</p> </li> <li> <p> <code>FOURTEEN_DAYS</code>The daily job count for the prior 14 days.</p> </li> </ul>"""
    max_results: NotRequired["capo_backup.types.max_results.MaxResults"]
    """<p>The maximum number of items to be returned.</p> <p>The value is an integer. Range of accepted values is from 1 to 500.</p>"""
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>The next item following a partial list of returned items. For example, if a request is made to return <code>MaxResults</code> number of items, <code>NextToken</code> allows you to return more items in your list starting at the location pointed to by the next token.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListScanJobSummariesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListScanJobSummariesInput:
    out: ListScanJobSummariesInput = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("MalwareScanner") is not None:
        import capo_backup.types.malware_scanner

        out["malware_scanner"] = capo_backup.types.malware_scanner.deserialize_json(
            data["MalwareScanner"]
        )
    if data.get("ScanResultStatus") is not None:
        import capo_backup.types.scan_result_status

        out["scan_result_status"] = (
            capo_backup.types.scan_result_status.deserialize_json(
                data["ScanResultStatus"]
            )
        )
    if data.get("State") is not None:
        import capo_backup.types.scan_job_status

        out["state"] = capo_backup.types.scan_job_status.deserialize_json(data["State"])
    if data.get("AggregationPeriod") is not None:
        import capo_backup.types.aggregation_period

        out["aggregation_period"] = (
            capo_backup.types.aggregation_period.deserialize_json(
                data["AggregationPeriod"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

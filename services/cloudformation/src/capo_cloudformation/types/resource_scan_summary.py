"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceScanSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.percentage_completed
    import capo_cloudformation.types.resource_scan_id
    import capo_cloudformation.types.resource_scan_status
    import capo_cloudformation.types.resource_scan_status_reason
    import capo_cloudformation.types.scan_type
    import capo_cloudformation.types.timestamp


class ResourceScanSummary(TypedDict, closed=True):
    resource_scan_id: NotRequired[
        "capo_cloudformation.types.resource_scan_id.ResourceScanId"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource scan.</p>"""
    status: NotRequired[
        "capo_cloudformation.types.resource_scan_status.ResourceScanStatus"
    ]
    """<p>Status of the resource scan.</p> <dl> <dt> IN_PROGRESS </dt> <dd> <p>The resource scan is still in progress.</p> </dd> <dt> COMPLETE </dt> <dd> <p>The resource scan is complete.</p> </dd> <dt> EXPIRED </dt> <dd> <p>The resource scan has expired.</p> </dd> <dt> FAILED </dt> <dd> <p>The resource scan has failed.</p> </dd> </dl>"""
    status_reason: NotRequired[
        "capo_cloudformation.types.resource_scan_status_reason.ResourceScanStatusReason"
    ]
    """<p>The reason for the resource scan status, providing more information if a failure happened.</p>"""
    start_time: NotRequired["capo_cloudformation.types.timestamp.Timestamp"]
    """<p>The time that the resource scan was started.</p>"""
    end_time: NotRequired["capo_cloudformation.types.timestamp.Timestamp"]
    """<p>The time that the resource scan was finished.</p>"""
    percentage_completed: NotRequired[
        "capo_cloudformation.types.percentage_completed.PercentageCompleted"
    ]
    """<p>The percentage of the resource scan that has been completed.</p>"""
    scan_type: NotRequired["capo_cloudformation.types.scan_type.ScanType"]
    """<p>The scan type that has been completed.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceScanSummary:
    out: ResourceScanSummary = {}  # type: ignore[typeddict-item]
    child_resource_scan_id = el.find("ResourceScanId")
    if child_resource_scan_id is not None:
        out["resource_scan_id"] = str(child_resource_scan_id.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        import capo_cloudformation.types.resource_scan_status

        out["status"] = (
            capo_cloudformation.types.resource_scan_status._deserialize_query(
                child_status
            )
        )
    child_status_reason = el.find("StatusReason")
    if child_status_reason is not None:
        out["status_reason"] = str(child_status_reason.text or "")
    child_start_time = el.find("StartTime")
    if child_start_time is not None:
        import capo_cloudformation.types.timestamp

        out["start_time"] = capo_cloudformation.types.timestamp._deserialize_query(
            child_start_time
        )
    child_end_time = el.find("EndTime")
    if child_end_time is not None:
        import capo_cloudformation.types.timestamp

        out["end_time"] = capo_cloudformation.types.timestamp._deserialize_query(
            child_end_time
        )
    child_percentage_completed = el.find("PercentageCompleted")
    if child_percentage_completed is not None:
        out["percentage_completed"] = float(child_percentage_completed.text or "")
    child_scan_type = el.find("ScanType")
    if child_scan_type is not None:
        import capo_cloudformation.types.scan_type

        out["scan_type"] = capo_cloudformation.types.scan_type._deserialize_query(
            child_scan_type
        )
    return out

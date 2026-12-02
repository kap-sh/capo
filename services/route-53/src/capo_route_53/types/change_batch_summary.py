"""Generated from Smithy shape ``com.amazonaws.route53#ChangeBatchSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_count
    import capo_route_53.types.change_history_operation
    import capo_route_53.types.change_request_id
    import capo_route_53.types.change_submitter
    import capo_route_53.types.resource_description
    import capo_route_53.types.resource_id
    import capo_route_53.types.time_stamp


class ChangeBatchSummary(TypedDict, closed=True):
    change_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>The ID of the change batch. This is the same ID that <code>ChangeResourceRecordSets</code> returns in <code>ChangeInfo/Id</code> and that you pass to <code>GetChange</code>.</p>"""
    operation: "capo_route_53.types.change_history_operation.ChangeHistoryOperation"
    """<p>The Route 53 API operation that submitted the change batch: <code>ChangeResourceRecordSets</code> or <code>CreateHostedZone</code>. New values might be added, so ignore values that your code doesn't recognize.</p>"""
    submitted_at: "capo_route_53.types.time_stamp.TimeStamp"
    """<p>The date and time, in UTC, when the change batch was submitted.</p>"""
    submitted_by: NotRequired["capo_route_53.types.change_submitter.ChangeSubmitter"]
    """<p>The Amazon Resource Name of the principal that submitted the request, for example, <code>arn:aws:sts::111122223333:assumed-role/Admin/my-session</code>. This element is absent when Route 53 has no principal to record for the change.</p>"""
    request_id: NotRequired["capo_route_53.types.change_request_id.ChangeRequestId"]
    """<p>The request ID of the call that submitted the change batch. CloudTrail records the same value in <code>requestID</code>, so you can use it to find the CloudTrail event for the change. This element is absent when there was no request.</p>"""
    comment: NotRequired["capo_route_53.types.resource_description.ResourceDescription"]
    """<p>The comment that was submitted with the change batch, if any.</p>"""
    change_count: "capo_route_53.types.change_count.ChangeCount"
    """<p>The number of changes in the change batch. For <code>CreateHostedZone</code>, the value is 0.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: ChangeBatchSummary, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "ChangeId").text = str(value["change_id"])
    import capo_route_53.types.change_history_operation

    capo_route_53.types.change_history_operation.serialize_xml(
        value["operation"], el, "Operation"
    )
    import capo_route_53.types.time_stamp

    capo_route_53.types.time_stamp.serialize_xml(
        value["submitted_at"], el, "SubmittedAt"
    )
    if "submitted_by" in value:
        SubElement(el, "SubmittedBy").text = str(value["submitted_by"])
    if "request_id" in value:
        SubElement(el, "RequestId").text = str(value["request_id"])
    if "comment" in value:
        SubElement(el, "Comment").text = str(value["comment"])
    SubElement(el, "ChangeCount").text = str(value["change_count"])


def deserialize_xml(el: Element) -> ChangeBatchSummary:
    out: ChangeBatchSummary = {}  # type: ignore[typeddict-item]
    child_change_id = el.find("ChangeId")
    if child_change_id is not None:
        out["change_id"] = str(child_change_id.text or "")
    else:
        out["change_id"] = ""
    child_operation = el.find("Operation")
    if child_operation is not None:
        import capo_route_53.types.change_history_operation

        out["operation"] = capo_route_53.types.change_history_operation.deserialize_xml(
            child_operation
        )
    else:
        import typing

        out["operation"] = typing.cast(
            "capo_route_53.types.change_history_operation.ChangeHistoryOperation", ""
        )
    child_submitted_at = el.find("SubmittedAt")
    if child_submitted_at is not None:
        import capo_route_53.types.time_stamp

        out["submitted_at"] = capo_route_53.types.time_stamp.deserialize_xml(
            child_submitted_at
        )
    else:
        import datetime

        out["submitted_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    child_submitted_by = el.find("SubmittedBy")
    if child_submitted_by is not None:
        out["submitted_by"] = str(child_submitted_by.text or "")
    child_request_id = el.find("RequestId")
    if child_request_id is not None:
        out["request_id"] = str(child_request_id.text or "")
    child_comment = el.find("Comment")
    if child_comment is not None:
        out["comment"] = str(child_comment.text or "")
    child_change_count = el.find("ChangeCount")
    if child_change_count is not None:
        out["change_count"] = int(child_change_count.text or "")
    else:
        out["change_count"] = 0
    return out

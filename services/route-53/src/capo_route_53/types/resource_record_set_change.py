"""Generated from Smithy shape ``com.amazonaws.route53#ResourceRecordSetChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.change_action
    import capo_route_53.types.change_history_operation
    import capo_route_53.types.change_request_id
    import capo_route_53.types.change_submitter
    import capo_route_53.types.resource_id
    import capo_route_53.types.resource_record_set
    import capo_route_53.types.time_stamp


class ResourceRecordSetChange(TypedDict, closed=True):
    change_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>The ID of the change batch that contains the change. To get every change in the change batch, specify this ID in <code>GetHostedZoneChangeBatch</code>.</p>"""
    operation: "capo_route_53.types.change_history_operation.ChangeHistoryOperation"
    """<p>The Route 53 API operation that submitted the change. New values might be added, so ignore values that your code doesn't recognize.</p>"""
    submitted_at: "capo_route_53.types.time_stamp.TimeStamp"
    """<p>The date and time, in UTC, when the change batch that contains the change was submitted.</p>"""
    submitted_by: NotRequired["capo_route_53.types.change_submitter.ChangeSubmitter"]
    """<p>The Amazon Resource Name of the principal that submitted the request. This element is absent when Route 53 has no principal to record for the change.</p>"""
    request_id: NotRequired["capo_route_53.types.change_request_id.ChangeRequestId"]
    """<p>The request ID of the call that submitted the change. CloudTrail records the same value in <code>requestID</code>. This element is absent when there was no request.</p>"""
    action: "capo_route_53.types.change_action.ChangeAction"
    """<p>The action in the change: <code>CREATE</code>, <code>DELETE</code>, or <code>UPSERT</code>.</p>"""
    resource_record_set: "capo_route_53.types.resource_record_set.ResourceRecordSet"
    """<p>The resource record set that the change wrote or deleted, in the same form that <code>ListResourceRecordSets</code> returns. For example, the name is in lowercase and ends with a dot. For an <code>UPSERT</code> or a <code>DELETE</code>, the response doesn't contain the values that the resource record set had before the change.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: ResourceRecordSetChange, parent: Element, tag: str) -> None:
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
    import capo_route_53.types.change_action

    capo_route_53.types.change_action.serialize_xml(value["action"], el, "Action")
    import capo_route_53.types.resource_record_set

    capo_route_53.types.resource_record_set.serialize_xml(
        value["resource_record_set"], el, "ResourceRecordSet"
    )


def deserialize_xml(el: Element) -> ResourceRecordSetChange:
    out: ResourceRecordSetChange = {}  # type: ignore[typeddict-item]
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
    child_action = el.find("Action")
    if child_action is not None:
        import capo_route_53.types.change_action

        out["action"] = capo_route_53.types.change_action.deserialize_xml(child_action)
    else:
        import typing

        out["action"] = typing.cast(
            "capo_route_53.types.change_action.ChangeAction", ""
        )
    child_resource_record_set = el.find("ResourceRecordSet")
    if child_resource_record_set is not None:
        import capo_route_53.types.resource_record_set

        out["resource_record_set"] = (
            capo_route_53.types.resource_record_set.deserialize_xml(
                child_resource_record_set
            )
        )
    else:
        raise DeserializationError(
            "ResourceRecordSetChange.resource_record_set required"
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceStatusEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.event_code
    import capo_ec2.types.instance_event_id
    import capo_ec2.types.string


class InstanceStatusEvent(TypedDict, closed=True):
    instance_event_id: NotRequired["capo_ec2.types.instance_event_id.InstanceEventId"]
    """<p>The ID of the event.</p>"""
    code: NotRequired["capo_ec2.types.event_code.EventCode"]
    """<p>The event code.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description of the event.</p> <p>After a scheduled event is completed, it can still be described for up to a week. If the event has been completed, this description starts with the following text: [Completed].</p>"""
    not_after: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The latest scheduled end time for the event.</p>"""
    not_before: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The earliest scheduled start time for the event.</p>"""
    not_before_deadline: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The deadline for starting the event.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceStatusEvent:
    out: InstanceStatusEvent = {}  # type: ignore[typeddict-item]
    child_instance_event_id = el.find("instanceEventId")
    if child_instance_event_id is not None:
        out["instance_event_id"] = str(child_instance_event_id.text or "")
    child_code = el.find("code")
    if child_code is not None:
        import capo_ec2.types.event_code

        out["code"] = capo_ec2.types.event_code._deserialize_ec2_query(child_code)
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_not_after = el.find("notAfter")
    if child_not_after is not None:
        import capo_ec2.types.date_time

        out["not_after"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_not_after
        )
    child_not_before = el.find("notBefore")
    if child_not_before is not None:
        import capo_ec2.types.date_time

        out["not_before"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_not_before
        )
    child_not_before_deadline = el.find("notBeforeDeadline")
    if child_not_before_deadline is not None:
        import capo_ec2.types.date_time

        out["not_before_deadline"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_not_before_deadline
        )
    return out

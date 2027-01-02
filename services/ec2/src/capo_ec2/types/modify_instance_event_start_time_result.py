"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyInstanceEventStartTimeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_status_event


class ModifyInstanceEventStartTimeResult(TypedDict, closed=True):
    event: NotRequired["capo_ec2.types.instance_status_event.InstanceStatusEvent"]
    """<p>Information about the event.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyInstanceEventStartTimeResult:
    out: ModifyInstanceEventStartTimeResult = {}  # type: ignore[typeddict-item]
    child_event = el.find("event")
    if child_event is not None:
        import capo_ec2.types.instance_status_event

        out["event"] = capo_ec2.types.instance_status_event._deserialize_ec2_query(
            child_event
        )
    return out

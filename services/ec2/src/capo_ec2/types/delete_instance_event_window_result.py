"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteInstanceEventWindowResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_event_window_state_change


class DeleteInstanceEventWindowResult(TypedDict, closed=True):
    instance_event_window_state: NotRequired[
        "capo_ec2.types.instance_event_window_state_change.InstanceEventWindowStateChange"
    ]
    """<p>The state of the event window.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteInstanceEventWindowResult:
    out: DeleteInstanceEventWindowResult = {}  # type: ignore[typeddict-item]
    child_instance_event_window_state = el.find("instanceEventWindowState")
    if child_instance_event_window_state is not None:
        import capo_ec2.types.instance_event_window_state_change

        out["instance_event_window_state"] = (
            capo_ec2.types.instance_event_window_state_change._deserialize_ec2_query(
                child_instance_event_window_state
            )
        )
    return out

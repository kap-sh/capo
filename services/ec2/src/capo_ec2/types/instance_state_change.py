"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceStateChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_state
    import capo_ec2.types.string


class InstanceStateChange(TypedDict, closed=True):
    instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the instance.</p>"""
    current_state: NotRequired["capo_ec2.types.instance_state.InstanceState"]
    """<p>The current state of the instance.</p>"""
    previous_state: NotRequired["capo_ec2.types.instance_state.InstanceState"]
    """<p>The previous state of the instance.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceStateChange:
    out: InstanceStateChange = {}  # type: ignore[typeddict-item]
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    child_current_state = el.find("currentState")
    if child_current_state is not None:
        import capo_ec2.types.instance_state

        out["current_state"] = capo_ec2.types.instance_state._deserialize_ec2_query(
            child_current_state
        )
    child_previous_state = el.find("previousState")
    if child_previous_state is not None:
        import capo_ec2.types.instance_state

        out["previous_state"] = capo_ec2.types.instance_state._deserialize_ec2_query(
            child_previous_state
        )
    return out

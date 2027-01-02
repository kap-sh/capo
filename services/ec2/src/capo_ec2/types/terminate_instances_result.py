"""Generated from Smithy shape ``com.amazonaws.ec2#TerminateInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_state_change_list


class TerminateInstancesResult(TypedDict, closed=True):
    terminating_instances: NotRequired[
        "capo_ec2.types.instance_state_change_list.InstanceStateChangeList"
    ]
    """<p>Information about the terminated instances.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TerminateInstancesResult:
    out: TerminateInstancesResult = {}  # type: ignore[typeddict-item]
    child_terminating_instances = el.find("instancesSet")
    if child_terminating_instances is not None:
        import capo_ec2.types.instance_state_change_list

        out["terminating_instances"] = (
            capo_ec2.types.instance_state_change_list._deserialize_ec2_query(
                child_terminating_instances
            )
        )
    return out

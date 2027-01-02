"""Generated from Smithy shape ``com.amazonaws.ec2#StopInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_state_change_list


class StopInstancesResult(TypedDict, closed=True):
    stopping_instances: NotRequired[
        "capo_ec2.types.instance_state_change_list.InstanceStateChangeList"
    ]
    """<p>Information about the stopped instances.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> StopInstancesResult:
    out: StopInstancesResult = {}  # type: ignore[typeddict-item]
    child_stopping_instances = el.find("instancesSet")
    if child_stopping_instances is not None:
        import capo_ec2.types.instance_state_change_list

        out["stopping_instances"] = (
            capo_ec2.types.instance_state_change_list._deserialize_ec2_query(
                child_stopping_instances
            )
        )
    return out

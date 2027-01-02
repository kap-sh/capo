"""Generated from Smithy shape ``com.amazonaws.ec2#StartInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_state_change_list


class StartInstancesResult(TypedDict, closed=True):
    starting_instances: NotRequired[
        "capo_ec2.types.instance_state_change_list.InstanceStateChangeList"
    ]
    """<p>Information about the started instances.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> StartInstancesResult:
    out: StartInstancesResult = {}  # type: ignore[typeddict-item]
    child_starting_instances = el.find("instancesSet")
    if child_starting_instances is not None:
        import capo_ec2.types.instance_state_change_list

        out["starting_instances"] = (
            capo_ec2.types.instance_state_change_list._deserialize_ec2_query(
                child_starting_instances
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.ec2#AvailableCapacity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.available_instance_capacity_list
    import capo_ec2.types.integer


class AvailableCapacity(TypedDict, closed=True):
    available_instance_capacity: NotRequired[
        "capo_ec2.types.available_instance_capacity_list.AvailableInstanceCapacityList"
    ]
    """<p>The number of instances that can be launched onto the Dedicated Host depending on the host's available capacity. For Dedicated Hosts that support multiple instance types, this parameter represents the number of instances for each instance size that is supported on the host.</p>"""
    available_v_cpus: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of vCPUs available for launching instances onto the Dedicated Host.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AvailableCapacity:
    out: AvailableCapacity = {}  # type: ignore[typeddict-item]
    child_available_instance_capacity = el.find("availableInstanceCapacity")
    if child_available_instance_capacity is not None:
        import capo_ec2.types.available_instance_capacity_list

        out["available_instance_capacity"] = (
            capo_ec2.types.available_instance_capacity_list._deserialize_ec2_query(
                child_available_instance_capacity
            )
        )
    child_available_v_cpus = el.find("availableVCpus")
    if child_available_v_cpus is not None:
        out["available_v_cpus"] = int(child_available_v_cpus.text or "")
    return out

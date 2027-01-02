"""Generated from Smithy shape ``com.amazonaws.lightsail#DetachInstancesFromLoadBalancerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.resource_name_list


class DetachInstancesFromLoadBalancerRequest(TypedDict, closed=True):
    load_balancer_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the Lightsail load balancer.</p>"""
    instance_names: "capo_lightsail.types.resource_name_list.ResourceNameList"
    """<p>An array of strings containing the names of the instances you want to detach from the load balancer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DetachInstancesFromLoadBalancerRequest) -> dict:
    out: dict = {}
    out["loadBalancerName"] = value["load_balancer_name"]
    import capo_lightsail.types.resource_name_list

    out["instanceNames"] = (
        capo_lightsail.types.resource_name_list._serialize_aws_json_1_1(
            value["instance_names"]
        )
    )
    return out

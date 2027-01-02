"""Generated from Smithy shape ``com.amazonaws.ec2#AnalysisLoadBalancerListener``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.port


class AnalysisLoadBalancerListener(TypedDict, closed=True):
    load_balancer_port: NotRequired["capo_ec2.types.port.Port"]
    """<p>The port on which the load balancer is listening.</p>"""
    instance_port: NotRequired["capo_ec2.types.port.Port"]
    """<p>[Classic Load Balancers] The back-end port for the listener.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AnalysisLoadBalancerListener:
    out: AnalysisLoadBalancerListener = {}  # type: ignore[typeddict-item]
    child_load_balancer_port = el.find("loadBalancerPort")
    if child_load_balancer_port is not None:
        out["load_balancer_port"] = int(child_load_balancer_port.text or "")
    child_instance_port = el.find("instancePort")
    if child_instance_port is not None:
        out["instance_port"] = int(child_instance_port.text or "")
    return out

"""Generated from Smithy shape ``com.amazonaws.lightsail#AttachLoadBalancerTlsCertificateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name


class AttachLoadBalancerTlsCertificateRequest(TypedDict, closed=True):
    load_balancer_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the load balancer to which you want to associate the SSL/TLS certificate.</p>"""
    certificate_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of your SSL/TLS certificate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttachLoadBalancerTlsCertificateRequest) -> dict:
    out: dict = {}
    out["loadBalancerName"] = value["load_balancer_name"]
    out["certificateName"] = value["certificate_name"]
    return out

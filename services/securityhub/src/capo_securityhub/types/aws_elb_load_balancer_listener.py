"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElbLoadBalancerListener``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsElbLoadBalancerListener(TypedDict, closed=True):
    instance_port: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The port on which the instance is listening.</p>"""
    instance_protocol: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The protocol to use to route traffic to instances.</p> <p>Valid values: <code>HTTP</code> | <code>HTTPS</code> | <code>TCP</code> | <code>SSL</code> </p>"""
    load_balancer_port: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The port on which the load balancer is listening.</p> <p>On EC2-VPC, you can specify any port from the range 1-65535.</p> <p>On EC2-Classic, you can specify any port from the following list: 25, 80, 443, 465, 587, 1024-65535.</p>"""
    protocol: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The load balancer transport protocol to use for routing.</p> <p>Valid values: <code>HTTP</code> | <code>HTTPS</code> | <code>TCP</code> | <code>SSL</code> </p>"""
    ssl_certificate_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the server certificate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElbLoadBalancerListener) -> dict:
    out: dict = {}
    if "instance_port" in value:
        out["InstancePort"] = value["instance_port"]
    if "instance_protocol" in value:
        out["InstanceProtocol"] = value["instance_protocol"]
    if "load_balancer_port" in value:
        out["LoadBalancerPort"] = value["load_balancer_port"]
    if "protocol" in value:
        out["Protocol"] = value["protocol"]
    if "ssl_certificate_id" in value:
        out["SslCertificateId"] = value["ssl_certificate_id"]
    return out


def _deserialize_json(data: dict) -> AwsElbLoadBalancerListener:
    out: AwsElbLoadBalancerListener = {}  # type: ignore[typeddict-item]
    if data.get("InstancePort") is not None:
        out["instance_port"] = data["InstancePort"]
    if data.get("InstanceProtocol") is not None:
        out["instance_protocol"] = data["InstanceProtocol"]
    if data.get("LoadBalancerPort") is not None:
        out["load_balancer_port"] = data["LoadBalancerPort"]
    if data.get("Protocol") is not None:
        out["protocol"] = data["Protocol"]
    if data.get("SslCertificateId") is not None:
        out["ssl_certificate_id"] = data["SslCertificateId"]
    return out

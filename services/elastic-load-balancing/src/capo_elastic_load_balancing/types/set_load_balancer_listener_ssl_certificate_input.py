"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#SetLoadBalancerListenerSSLCertificateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.access_point_port
    import capo_elastic_load_balancing.types.ssl_certificate_id


class SetLoadBalancerListenerSSLCertificateInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    load_balancer_port: (
        "capo_elastic_load_balancing.types.access_point_port.AccessPointPort"
    )
    """<p>The port that uses the specified SSL certificate.</p>"""
    ssl_certificate_id: (
        "capo_elastic_load_balancing.types.ssl_certificate_id.SSLCertificateId"
    )
    """<p>The Amazon Resource Name (ARN) of the SSL certificate.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetLoadBalancerListenerSSLCertificateInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    pairs.append((f"{key_prefix}LoadBalancerPort", str(value["load_balancer_port"])))
    pairs.append((f"{key_prefix}SSLCertificateId", str(value["ssl_certificate_id"])))

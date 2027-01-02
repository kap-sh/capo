"""Generated from Smithy shape ``com.amazonaws.eks#KubernetesNetworkConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.elastic_load_balancing
    import capo_eks.types.ip_family
    import capo_eks.types.string


class KubernetesNetworkConfigResponse(TypedDict, closed=True):
    service_ipv4_cidr: NotRequired["capo_eks.types.string.String"]
    """<p>The CIDR block that Kubernetes <code>Pod</code> and <code>Service</code> object IP addresses are assigned from. Kubernetes assigns addresses from an <code>IPv4</code> CIDR block assigned to a subnet that the node is in. If you didn't specify a CIDR block when you created the cluster, then Kubernetes assigns addresses from either the <code>10.100.0.0/16</code> or <code>172.20.0.0/16</code> CIDR blocks. If this was specified, then it was specified when the cluster was created and it can't be changed.</p>"""
    service_ipv6_cidr: NotRequired["capo_eks.types.string.String"]
    """<p>The CIDR block that Kubernetes pod and service IP addresses are assigned from if you created a 1.21 or later cluster with version 1.10.1 or later of the Amazon VPC CNI add-on and specified <code>ipv6</code> for <b>ipFamily</b> when you created the cluster. Kubernetes assigns service addresses from the unique local address range (<code>fc00::/7</code>) because you can't specify a custom IPv6 CIDR block when you create the cluster.</p>"""
    ip_family: NotRequired["capo_eks.types.ip_family.IpFamily"]
    """<p>The IP family used to assign Kubernetes <code>Pod</code> and <code>Service</code> objects IP addresses. The IP family is always <code>ipv4</code>, unless you have a <code>1.21</code> or later cluster running version <code>1.10.1</code> or later of the Amazon VPC CNI plugin for Kubernetes and specified <code>ipv6</code> when you created the cluster. </p>"""
    elastic_load_balancing: NotRequired[
        "capo_eks.types.elastic_load_balancing.ElasticLoadBalancing"
    ]
    """<p>Indicates the current configuration of the load balancing capability on your EKS Auto Mode cluster. For example, if the capability is enabled or disabled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KubernetesNetworkConfigResponse:
    out: KubernetesNetworkConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceIpv4Cidr") is not None:
        out["service_ipv4_cidr"] = data["serviceIpv4Cidr"]
    if data.get("serviceIpv6Cidr") is not None:
        out["service_ipv6_cidr"] = data["serviceIpv6Cidr"]
    if data.get("ipFamily") is not None:
        import capo_eks.types.ip_family

        out["ip_family"] = capo_eks.types.ip_family._deserialize_json(data["ipFamily"])
    if data.get("elasticLoadBalancing") is not None:
        import capo_eks.types.elastic_load_balancing

        out["elastic_load_balancing"] = (
            capo_eks.types.elastic_load_balancing._deserialize_json(
                data["elasticLoadBalancing"]
            )
        )
    return out

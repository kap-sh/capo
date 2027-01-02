"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#SubnetMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.allocation_id
    import capo_elastic_load_balancing_v2.types.i_pv6_address
    import capo_elastic_load_balancing_v2.types.private_i_pv4_address
    import capo_elastic_load_balancing_v2.types.source_nat_ipv6_prefix
    import capo_elastic_load_balancing_v2.types.subnet_id


class SubnetMapping(TypedDict, closed=True):
    subnet_id: NotRequired["capo_elastic_load_balancing_v2.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet.</p>"""
    allocation_id: NotRequired[
        "capo_elastic_load_balancing_v2.types.allocation_id.AllocationId"
    ]
    """<p>[Network Load Balancers] The allocation ID of the Elastic IP address for an internet-facing load balancer.</p>"""
    private_i_pv4_address: NotRequired[
        "capo_elastic_load_balancing_v2.types.private_i_pv4_address.PrivateIPv4Address"
    ]
    """<p>[Network Load Balancers] The private IPv4 address for an internal load balancer.</p>"""
    i_pv6_address: NotRequired[
        "capo_elastic_load_balancing_v2.types.i_pv6_address.IPv6Address"
    ]
    """<p>[Network Load Balancers] The IPv6 address.</p>"""
    source_nat_ipv6_prefix: NotRequired[
        "capo_elastic_load_balancing_v2.types.source_nat_ipv6_prefix.SourceNatIpv6Prefix"
    ]
    """<p>[Network Load Balancers with UDP listeners] The IPv6 prefix to use for source NAT. Specify an IPv6 prefix (/80 netmask) from the subnet CIDR block or <code>auto_assigned</code> to use an IPv6 prefix selected at random from the subnet CIDR block.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SubnetMapping, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subnet_id" in value:
        pairs.append((f"{key_prefix}SubnetId", str(value["subnet_id"])))
    if "allocation_id" in value:
        pairs.append((f"{key_prefix}AllocationId", str(value["allocation_id"])))
    if "private_i_pv4_address" in value:
        pairs.append(
            (f"{key_prefix}PrivateIPv4Address", str(value["private_i_pv4_address"]))
        )
    if "i_pv6_address" in value:
        pairs.append((f"{key_prefix}IPv6Address", str(value["i_pv6_address"])))
    if "source_nat_ipv6_prefix" in value:
        pairs.append(
            (f"{key_prefix}SourceNatIpv6Prefix", str(value["source_nat_ipv6_prefix"]))
        )

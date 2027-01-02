"""Generated from Smithy shape ``com.amazonaws.ec2#SubnetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.subnet_id


class SubnetConfiguration(TypedDict, closed=True):
    subnet_id: NotRequired["capo_ec2.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet.</p>"""
    ipv4: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address to assign to the endpoint network interface in the subnet. You must provide an IPv4 address if the VPC endpoint supports IPv4.</p> <p>If you specify an IPv4 address when modifying a VPC endpoint, we replace the existing endpoint network interface with a new endpoint network interface with this IP address. This process temporarily disconnects the subnet and the VPC endpoint.</p>"""
    ipv6: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 address to assign to the endpoint network interface in the subnet. You must provide an IPv6 address if the VPC endpoint supports IPv6.</p> <p>If you specify an IPv6 address when modifying a VPC endpoint, we replace the existing endpoint network interface with a new endpoint network interface with this IP address. This process temporarily disconnects the subnet and the VPC endpoint.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SubnetConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subnet_id" in value:
        pairs.append((f"{key_prefix}SubnetId", str(value["subnet_id"])))
    if "ipv4" in value:
        pairs.append((f"{key_prefix}Ipv4", str(value["ipv4"])))
    if "ipv6" in value:
        pairs.append((f"{key_prefix}Ipv6", str(value["ipv6"])))

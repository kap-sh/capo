"""Generated from Smithy shape ``com.amazonaws.ec2#AssignPrivateNatGatewayAddressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ip_list
    import capo_ec2.types.nat_gateway_id
    import capo_ec2.types.private_ip_address_count


class AssignPrivateNatGatewayAddressRequest(TypedDict, closed=True):
    nat_gateway_id: NotRequired["capo_ec2.types.nat_gateway_id.NatGatewayId"]
    """<p>The ID of the NAT gateway.</p>"""
    private_ip_addresses: NotRequired["capo_ec2.types.ip_list.IpList"]
    """<p>The private IPv4 addresses you want to assign to the private NAT gateway.</p>"""
    private_ip_address_count: NotRequired[
        "capo_ec2.types.private_ip_address_count.PrivateIpAddressCount"
    ]
    """<p>The number of private IP addresses to assign to the NAT gateway. You can't specify this parameter when also specifying private IP addresses.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AssignPrivateNatGatewayAddressRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "nat_gateway_id" in value:
        pairs.append((f"{key_prefix}NatGatewayId", str(value["nat_gateway_id"])))
    if "private_ip_addresses" in value:
        import capo_ec2.types.ip_list

        capo_ec2.types.ip_list._serialize_ec2_query(
            value["private_ip_addresses"], pairs, f"{key_prefix}PrivateIpAddress"
        )
    if "private_ip_address_count" in value:
        pairs.append(
            (
                f"{key_prefix}PrivateIpAddressCount",
                str(value["private_ip_address_count"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))

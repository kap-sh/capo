"""Generated from Smithy shape ``com.amazonaws.ec2#AssociateDhcpOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.defaulting_dhcp_options_id
    import capo_ec2.types.vpc_id


class AssociateDhcpOptionsRequest(TypedDict, closed=True):
    dhcp_options_id: NotRequired[
        "capo_ec2.types.defaulting_dhcp_options_id.DefaultingDhcpOptionsId"
    ]
    """<p>The ID of the DHCP options set, or <code>default</code> to associate no DHCP options with the VPC.</p>"""
    vpc_id: NotRequired["capo_ec2.types.vpc_id.VpcId"]
    """<p>The ID of the VPC.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AssociateDhcpOptionsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dhcp_options_id" in value:
        pairs.append((f"{key_prefix}DhcpOptionsId", str(value["dhcp_options_id"])))
    if "vpc_id" in value:
        pairs.append((f"{key_prefix}VpcId", str(value["vpc_id"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))

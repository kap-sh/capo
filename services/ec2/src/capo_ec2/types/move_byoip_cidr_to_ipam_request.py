"""Generated from Smithy shape ``com.amazonaws.ec2#MoveByoipCidrToIpamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ipam_pool_id
    import capo_ec2.types.string


class MoveByoipCidrToIpamRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The BYOIP CIDR.</p>"""
    ipam_pool_id: NotRequired["capo_ec2.types.ipam_pool_id.IpamPoolId"]
    """<p>The IPAM pool ID.</p>"""
    ipam_pool_owner: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID of the owner of the IPAM pool.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: MoveByoipCidrToIpamRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "cidr" in value:
        pairs.append((f"{key_prefix}Cidr", str(value["cidr"])))
    if "ipam_pool_id" in value:
        pairs.append((f"{key_prefix}IpamPoolId", str(value["ipam_pool_id"])))
    if "ipam_pool_owner" in value:
        pairs.append((f"{key_prefix}IpamPoolOwner", str(value["ipam_pool_owner"])))

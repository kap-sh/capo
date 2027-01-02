"""Generated from Smithy shape ``com.amazonaws.ec2#ReleaseIpamPoolAllocationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ipam_pool_allocation_id
    import capo_ec2.types.ipam_pool_id
    import capo_ec2.types.string


class ReleaseIpamPoolAllocationRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipam_pool_id: NotRequired["capo_ec2.types.ipam_pool_id.IpamPoolId"]
    """<p>The ID of the IPAM pool which contains the allocation you want to release.</p>"""
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The CIDR of the allocation you want to release.</p>"""
    ipam_pool_allocation_id: NotRequired[
        "capo_ec2.types.ipam_pool_allocation_id.IpamPoolAllocationId"
    ]
    """<p>The ID of the allocation.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReleaseIpamPoolAllocationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipam_pool_id" in value:
        pairs.append((f"{key_prefix}IpamPoolId", str(value["ipam_pool_id"])))
    if "cidr" in value:
        pairs.append((f"{key_prefix}Cidr", str(value["cidr"])))
    if "ipam_pool_allocation_id" in value:
        pairs.append(
            (f"{key_prefix}IpamPoolAllocationId", str(value["ipam_pool_allocation_id"]))
        )

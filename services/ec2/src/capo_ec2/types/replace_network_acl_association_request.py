"""Generated from Smithy shape ``com.amazonaws.ec2#ReplaceNetworkAclAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.network_acl_association_id
    import capo_ec2.types.network_acl_id


class ReplaceNetworkAclAssociationRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    association_id: NotRequired[
        "capo_ec2.types.network_acl_association_id.NetworkAclAssociationId"
    ]
    """<p>The ID of the current association between the original network ACL and the subnet.</p>"""
    network_acl_id: NotRequired["capo_ec2.types.network_acl_id.NetworkAclId"]
    """<p>The ID of the new network ACL to associate with the subnet.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReplaceNetworkAclAssociationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "association_id" in value:
        pairs.append((f"{key_prefix}AssociationId", str(value["association_id"])))
    if "network_acl_id" in value:
        pairs.append((f"{key_prefix}NetworkAclId", str(value["network_acl_id"])))

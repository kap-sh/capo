"""Generated from Smithy shape ``com.amazonaws.ec2#RevokeClientVpnIngressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.client_vpn_endpoint_id
    import capo_ec2.types.string


class RevokeClientVpnIngressRequest(TypedDict, closed=True):
    client_vpn_endpoint_id: NotRequired[
        "capo_ec2.types.client_vpn_endpoint_id.ClientVpnEndpointId"
    ]
    """<p>The ID of the Client VPN endpoint with which the authorization rule is associated.</p>"""
    target_network_cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address range, in CIDR notation, of the network for which access is being removed.</p>"""
    access_group_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Active Directory group for which to revoke access. </p>"""
    revoke_all_groups: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether access should be revoked for all groups for a single <code>TargetNetworkCidr</code> that earlier authorized ingress for all groups using <code>AuthorizeAllGroups</code>. This does not impact other authorization rules that allowed ingress to the same <code>TargetNetworkCidr</code> with a specific <code>AccessGroupId</code>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RevokeClientVpnIngressRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_vpn_endpoint_id" in value:
        pairs.append(
            (f"{key_prefix}ClientVpnEndpointId", str(value["client_vpn_endpoint_id"]))
        )
    if "target_network_cidr" in value:
        pairs.append(
            (f"{key_prefix}TargetNetworkCidr", str(value["target_network_cidr"]))
        )
    if "access_group_id" in value:
        pairs.append((f"{key_prefix}AccessGroupId", str(value["access_group_id"])))
    if "revoke_all_groups" in value:
        pairs.append(
            (
                f"{key_prefix}RevokeAllGroups",
                "true" if value["revoke_all_groups"] else "false",
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))

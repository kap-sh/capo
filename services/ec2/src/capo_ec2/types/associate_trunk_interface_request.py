"""Generated from Smithy shape ``com.amazonaws.ec2#AssociateTrunkInterfaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.network_interface_id
    import capo_ec2.types.string


class AssociateTrunkInterfaceRequest(TypedDict, closed=True):
    branch_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the branch network interface.</p>"""
    trunk_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the trunk network interface.</p>"""
    vlan_id: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The ID of the VLAN. This applies to the VLAN protocol.</p>"""
    gre_key: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The application key. This applies to the GRE protocol.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensuring idempotency</a>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AssociateTrunkInterfaceRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "branch_interface_id" in value:
        pairs.append(
            (f"{key_prefix}BranchInterfaceId", str(value["branch_interface_id"]))
        )
    if "trunk_interface_id" in value:
        pairs.append(
            (f"{key_prefix}TrunkInterfaceId", str(value["trunk_interface_id"]))
        )
    if "vlan_id" in value:
        pairs.append((f"{key_prefix}VlanId", str(value["vlan_id"])))
    if "gre_key" in value:
        pairs.append((f"{key_prefix}GreKey", str(value["gre_key"])))
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))

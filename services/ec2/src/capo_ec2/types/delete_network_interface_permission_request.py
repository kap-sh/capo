"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteNetworkInterfacePermissionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.network_interface_permission_id


class DeleteNetworkInterfacePermissionRequest(TypedDict, closed=True):
    network_interface_permission_id: NotRequired[
        "capo_ec2.types.network_interface_permission_id.NetworkInterfacePermissionId"
    ]
    """<p>The ID of the network interface permission.</p>"""
    force: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Specify <code>true</code> to remove the permission even if the network interface is attached to an instance.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteNetworkInterfacePermissionRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "network_interface_permission_id" in value:
        pairs.append(
            (
                f"{key_prefix}NetworkInterfacePermissionId",
                str(value["network_interface_permission_id"]),
            )
        )
    if "force" in value:
        pairs.append((f"{key_prefix}Force", "true" if value["force"] else "false"))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))

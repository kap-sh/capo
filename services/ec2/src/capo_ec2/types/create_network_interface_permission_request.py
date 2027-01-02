"""Generated from Smithy shape ``com.amazonaws.ec2#CreateNetworkInterfacePermissionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.interface_permission_type
    import capo_ec2.types.network_interface_id
    import capo_ec2.types.string


class CreateNetworkInterfacePermissionRequest(TypedDict, closed=True):
    network_interface_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the network interface.</p>"""
    aws_account_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account ID.</p>"""
    aws_service: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services service. Currently not supported.</p>"""
    permission: NotRequired[
        "capo_ec2.types.interface_permission_type.InterfacePermissionType"
    ]
    """<p>The type of permission to grant.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateNetworkInterfacePermissionRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "network_interface_id" in value:
        pairs.append(
            (f"{key_prefix}NetworkInterfaceId", str(value["network_interface_id"]))
        )
    if "aws_account_id" in value:
        pairs.append((f"{key_prefix}AwsAccountId", str(value["aws_account_id"])))
    if "aws_service" in value:
        pairs.append((f"{key_prefix}AwsService", str(value["aws_service"])))
    if "permission" in value:
        import capo_ec2.types.interface_permission_type

        capo_ec2.types.interface_permission_type._serialize_ec2_query(
            value["permission"], pairs, f"{key_prefix}Permission"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))

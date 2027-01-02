"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteSecondaryNetworkAclAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.secondary_network_acl_association_id
    import capo_ec2.types.string


class DeleteSecondaryNetworkAclAssociationRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensure Idempotency</a>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    secondary_network_acl_association_id: NotRequired[
        "capo_ec2.types.secondary_network_acl_association_id.SecondaryNetworkAclAssociationId"
    ]
    """<p>The ID of the secondary network ACL association.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteSecondaryNetworkAclAssociationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "secondary_network_acl_association_id" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclAssociationId",
                str(value["secondary_network_acl_association_id"]),
            )
        )

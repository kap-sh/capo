"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteSecondaryNetworkAclEntriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.secondary_network_acl_entry_key_request_list
    import capo_ec2.types.secondary_network_acl_id


class DeleteSecondaryNetworkAclEntriesRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    entries: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_key_request_list.SecondaryNetworkAclEntryKeyRequestList"
    ]
    """<p>The entries to delete. Each entry must exist in the secondary network ACL.</p>"""
    secondary_network_acl_id: NotRequired[
        "capo_ec2.types.secondary_network_acl_id.SecondaryNetworkAclId"
    ]
    """<p>The ID of the secondary network ACL.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteSecondaryNetworkAclEntriesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "entries" in value:
        import capo_ec2.types.secondary_network_acl_entry_key_request_list

        capo_ec2.types.secondary_network_acl_entry_key_request_list._serialize_ec2_query(
            value["entries"], pairs, f"{key_prefix}Entry"
        )
    if "secondary_network_acl_id" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclId",
                str(value["secondary_network_acl_id"]),
            )
        )

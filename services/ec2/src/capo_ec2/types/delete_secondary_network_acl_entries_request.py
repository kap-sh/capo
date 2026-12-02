"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteSecondaryNetworkAclEntriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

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
def serialize_ec2_query(
    value: DeleteSecondaryNetworkAclEntriesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "entries" in value:
        import capo_ec2.types.secondary_network_acl_entry_key_request_list

        capo_ec2.types.secondary_network_acl_entry_key_request_list.serialize_ec2_query(
            value["entries"], pairs, f"{key_prefix}Entry"
        )
    if "secondary_network_acl_id" in value:
        pairs.append(
            (
                f"{key_prefix}SecondaryNetworkAclId",
                str(value["secondary_network_acl_id"]),
            )
        )


def deserialize_ec2_query(el: Element) -> DeleteSecondaryNetworkAclEntriesRequest:
    out: DeleteSecondaryNetworkAclEntriesRequest = {}  # type: ignore[typeddict-item]
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_entries = el.find("Entry")
    if child_entries is not None:
        import capo_ec2.types.secondary_network_acl_entry_key_request_list

        out["entries"] = (
            capo_ec2.types.secondary_network_acl_entry_key_request_list.deserialize_ec2_query(
                child_entries
            )
        )
    child_secondary_network_acl_id = el.find("SecondaryNetworkAclId")
    if child_secondary_network_acl_id is not None:
        out["secondary_network_acl_id"] = str(child_secondary_network_acl_id.text or "")
    return out

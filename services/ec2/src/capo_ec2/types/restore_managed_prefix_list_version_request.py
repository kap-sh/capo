"""Generated from Smithy shape ``com.amazonaws.ec2#RestoreManagedPrefixListVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.long
    import capo_ec2.types.prefix_list_resource_id


class RestoreManagedPrefixListVersionRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    prefix_list_id: NotRequired[
        "capo_ec2.types.prefix_list_resource_id.PrefixListResourceId"
    ]
    """<p>The ID of the prefix list.</p>"""
    previous_version: NotRequired["capo_ec2.types.long.Long"]
    """<p>The version to restore.</p>"""
    current_version: NotRequired["capo_ec2.types.long.Long"]
    """<p>The current version number for the prefix list.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RestoreManagedPrefixListVersionRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "prefix_list_id" in value:
        pairs.append((f"{key_prefix}PrefixListId", str(value["prefix_list_id"])))
    if "previous_version" in value:
        pairs.append((f"{key_prefix}PreviousVersion", str(value["previous_version"])))
    if "current_version" in value:
        pairs.append((f"{key_prefix}CurrentVersion", str(value["current_version"])))

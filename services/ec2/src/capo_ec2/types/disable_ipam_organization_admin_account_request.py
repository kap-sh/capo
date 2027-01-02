"""Generated from Smithy shape ``com.amazonaws.ec2#DisableIpamOrganizationAdminAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class DisableIpamOrganizationAdminAccountRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    delegated_admin_account_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The Organizations member account ID that you want to disable as IPAM account.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DisableIpamOrganizationAdminAccountRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "delegated_admin_account_id" in value:
        pairs.append(
            (
                f"{key_prefix}DelegatedAdminAccountId",
                str(value["delegated_admin_account_id"]),
            )
        )

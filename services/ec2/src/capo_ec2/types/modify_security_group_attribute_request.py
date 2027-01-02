"""Generated from Smithy shape ``com.amazonaws.ec2#ModifySecurityGroupAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integer
    import capo_ec2.types.security_group_id


class ModifySecurityGroupAttributeRequest(TypedDict, closed=True):
    group_id: NotRequired["capo_ec2.types.security_group_id.SecurityGroupId"]
    """<p>The ID of the security group.</p>"""
    max_rules: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The maximum number of inbound or outbound rules for the security group. The value must be at least 1 and can't exceed your quota for security group rules per network interface. If the security group has a <code>MaxRules</code> value, the new value must differ from it.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifySecurityGroupAttributeRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "group_id" in value:
        pairs.append((f"{key_prefix}GroupId", str(value["group_id"])))
    if "max_rules" in value:
        pairs.append((f"{key_prefix}MaxRules", str(value["max_rules"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))

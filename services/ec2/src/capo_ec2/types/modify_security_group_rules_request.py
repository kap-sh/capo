"""Generated from Smithy shape ``com.amazonaws.ec2#ModifySecurityGroupRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.security_group_id
    import capo_ec2.types.security_group_rule_update_list


class ModifySecurityGroupRulesRequest(TypedDict, closed=True):
    group_id: NotRequired["capo_ec2.types.security_group_id.SecurityGroupId"]
    """<p>The ID of the security group.</p>"""
    security_group_rules: NotRequired[
        "capo_ec2.types.security_group_rule_update_list.SecurityGroupRuleUpdateList"
    ]
    """<p>Information about the security group properties to update.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifySecurityGroupRulesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "group_id" in value:
        pairs.append((f"{key_prefix}GroupId", str(value["group_id"])))
    if "security_group_rules" in value:
        import capo_ec2.types.security_group_rule_update_list

        capo_ec2.types.security_group_rule_update_list._serialize_ec2_query(
            value["security_group_rules"], pairs, f"{key_prefix}SecurityGroupRule"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))

"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupRuleUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.security_group_rule_id
    import capo_ec2.types.security_group_rule_request


class SecurityGroupRuleUpdate(TypedDict, closed=True):
    security_group_rule_id: NotRequired[
        "capo_ec2.types.security_group_rule_id.SecurityGroupRuleId"
    ]
    """<p>The ID of the security group rule.</p>"""
    security_group_rule: NotRequired[
        "capo_ec2.types.security_group_rule_request.SecurityGroupRuleRequest"
    ]
    """<p>Information about the security group rule.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecurityGroupRuleUpdate, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "security_group_rule_id" in value:
        pairs.append(
            (f"{key_prefix}SecurityGroupRuleId", str(value["security_group_rule_id"]))
        )
    if "security_group_rule" in value:
        import capo_ec2.types.security_group_rule_request

        capo_ec2.types.security_group_rule_request._serialize_ec2_query(
            value["security_group_rule"], pairs, f"{key_prefix}SecurityGroupRule"
        )

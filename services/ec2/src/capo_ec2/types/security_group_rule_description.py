"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupRuleDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class SecurityGroupRuleDescription(TypedDict, closed=True):
    security_group_rule_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the security group rule.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of the security group rule.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecurityGroupRuleDescription, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "security_group_rule_id" in value:
        pairs.append(
            (f"{key_prefix}SecurityGroupRuleId", str(value["security_group_rule_id"]))
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))

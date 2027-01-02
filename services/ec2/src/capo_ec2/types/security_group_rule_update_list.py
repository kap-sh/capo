"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupRuleUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.security_group_rule_update

SecurityGroupRuleUpdateList: TypeAlias = list[
    "capo_ec2.types.security_group_rule_update.SecurityGroupRuleUpdate"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecurityGroupRuleUpdateList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.security_group_rule_update

        capo_ec2.types.security_group_rule_update._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )

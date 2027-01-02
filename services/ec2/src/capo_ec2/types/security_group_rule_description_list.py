"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupRuleDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.security_group_rule_description

SecurityGroupRuleDescriptionList: TypeAlias = list[
    "capo_ec2.types.security_group_rule_description.SecurityGroupRuleDescription"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecurityGroupRuleDescriptionList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.security_group_rule_description

        capo_ec2.types.security_group_rule_description._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )

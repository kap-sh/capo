"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupSourceStatelessRuleMatchAttributesTcpFlagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_tcp_flags

RuleGroupSourceStatelessRuleMatchAttributesTcpFlagsList: TypeAlias = list[
    "capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_tcp_flags.RuleGroupSourceStatelessRuleMatchAttributesTcpFlags"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: RuleGroupSourceStatelessRuleMatchAttributesTcpFlagsList,
) -> list:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_tcp_flags

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_tcp_flags._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> RuleGroupSourceStatelessRuleMatchAttributesTcpFlagsList:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_tcp_flags

    out: RuleGroupSourceStatelessRuleMatchAttributesTcpFlagsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_tcp_flags._deserialize_json(
                item
            )
        )
    return out

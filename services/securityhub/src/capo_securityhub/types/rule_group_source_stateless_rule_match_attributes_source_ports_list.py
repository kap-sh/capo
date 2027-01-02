"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupSourceStatelessRuleMatchAttributesSourcePortsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_source_ports

RuleGroupSourceStatelessRuleMatchAttributesSourcePortsList: TypeAlias = list[
    "capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_source_ports.RuleGroupSourceStatelessRuleMatchAttributesSourcePorts"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: RuleGroupSourceStatelessRuleMatchAttributesSourcePortsList,
) -> list:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_source_ports

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_source_ports._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> RuleGroupSourceStatelessRuleMatchAttributesSourcePortsList:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_source_ports

    out: RuleGroupSourceStatelessRuleMatchAttributesSourcePortsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_source_ports._deserialize_json(
                item
            )
        )
    return out

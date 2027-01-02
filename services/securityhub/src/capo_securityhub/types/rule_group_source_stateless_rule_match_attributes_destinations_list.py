"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupSourceStatelessRuleMatchAttributesDestinationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_destinations

RuleGroupSourceStatelessRuleMatchAttributesDestinationsList: TypeAlias = list[
    "capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_destinations.RuleGroupSourceStatelessRuleMatchAttributesDestinations"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: RuleGroupSourceStatelessRuleMatchAttributesDestinationsList,
) -> list:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_destinations

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_destinations._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> RuleGroupSourceStatelessRuleMatchAttributesDestinationsList:
    import capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_destinations

    out: RuleGroupSourceStatelessRuleMatchAttributesDestinationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.rule_group_source_stateless_rule_match_attributes_destinations._deserialize_json(
                item
            )
        )
    return out

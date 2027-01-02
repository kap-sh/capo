"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupSourceStatefulRulesOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.rule_group_source_stateful_rules_options_details

RuleGroupSourceStatefulRulesOptionsList: TypeAlias = list[
    "capo_securityhub.types.rule_group_source_stateful_rules_options_details.RuleGroupSourceStatefulRulesOptionsDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleGroupSourceStatefulRulesOptionsList) -> list:
    import capo_securityhub.types.rule_group_source_stateful_rules_options_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.rule_group_source_stateful_rules_options_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> RuleGroupSourceStatefulRulesOptionsList:
    import capo_securityhub.types.rule_group_source_stateful_rules_options_details

    out: RuleGroupSourceStatefulRulesOptionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.rule_group_source_stateful_rules_options_details._deserialize_json(
                item
            )
        )
    return out

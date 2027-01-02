"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.rule_group_source_list_details
    import capo_securityhub.types.rule_group_source_stateful_rules_list
    import capo_securityhub.types.rule_group_source_stateless_rules_and_custom_actions_details


class RuleGroupSource(TypedDict, closed=True):
    rules_source_list: NotRequired[
        "capo_securityhub.types.rule_group_source_list_details.RuleGroupSourceListDetails"
    ]
    """<p>Stateful inspection criteria for a domain list rule group. A domain list rule group determines access by specific protocols to specific domains.</p>"""
    rules_string: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Stateful inspection criteria, provided in Suricata compatible intrusion prevention system (IPS) rules.</p>"""
    stateful_rules: NotRequired[
        "capo_securityhub.types.rule_group_source_stateful_rules_list.RuleGroupSourceStatefulRulesList"
    ]
    """<p>Suricata rule specifications.</p>"""
    stateless_rules_and_custom_actions: NotRequired[
        "capo_securityhub.types.rule_group_source_stateless_rules_and_custom_actions_details.RuleGroupSourceStatelessRulesAndCustomActionsDetails"
    ]
    """<p>The stateless rules and custom actions used by a stateless rule group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuleGroupSource) -> dict:
    out: dict = {}
    if "rules_source_list" in value:
        import capo_securityhub.types.rule_group_source_list_details

        out["RulesSourceList"] = (
            capo_securityhub.types.rule_group_source_list_details._serialize_json(
                value["rules_source_list"]
            )
        )
    if "rules_string" in value:
        out["RulesString"] = value["rules_string"]
    if "stateful_rules" in value:
        import capo_securityhub.types.rule_group_source_stateful_rules_list

        out["StatefulRules"] = (
            capo_securityhub.types.rule_group_source_stateful_rules_list._serialize_json(
                value["stateful_rules"]
            )
        )
    if "stateless_rules_and_custom_actions" in value:
        import capo_securityhub.types.rule_group_source_stateless_rules_and_custom_actions_details

        out["StatelessRulesAndCustomActions"] = (
            capo_securityhub.types.rule_group_source_stateless_rules_and_custom_actions_details._serialize_json(
                value["stateless_rules_and_custom_actions"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RuleGroupSource:
    out: RuleGroupSource = {}  # type: ignore[typeddict-item]
    if data.get("RulesSourceList") is not None:
        import capo_securityhub.types.rule_group_source_list_details

        out["rules_source_list"] = (
            capo_securityhub.types.rule_group_source_list_details._deserialize_json(
                data["RulesSourceList"]
            )
        )
    if data.get("RulesString") is not None:
        out["rules_string"] = data["RulesString"]
    if data.get("StatefulRules") is not None:
        import capo_securityhub.types.rule_group_source_stateful_rules_list

        out["stateful_rules"] = (
            capo_securityhub.types.rule_group_source_stateful_rules_list._deserialize_json(
                data["StatefulRules"]
            )
        )
    if data.get("StatelessRulesAndCustomActions") is not None:
        import capo_securityhub.types.rule_group_source_stateless_rules_and_custom_actions_details

        out["stateless_rules_and_custom_actions"] = (
            capo_securityhub.types.rule_group_source_stateless_rules_and_custom_actions_details._deserialize_json(
                data["StatelessRulesAndCustomActions"]
            )
        )
    return out

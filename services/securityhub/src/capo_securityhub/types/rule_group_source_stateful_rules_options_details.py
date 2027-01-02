"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupSourceStatefulRulesOptionsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.rule_group_source_stateful_rules_rule_options_settings_list


class RuleGroupSourceStatefulRulesOptionsDetails(TypedDict, closed=True):
    keyword: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A keyword to look for.</p>"""
    settings: NotRequired[
        "capo_securityhub.types.rule_group_source_stateful_rules_rule_options_settings_list.RuleGroupSourceStatefulRulesRuleOptionsSettingsList"
    ]
    """<p>A list of settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuleGroupSourceStatefulRulesOptionsDetails) -> dict:
    out: dict = {}
    if "keyword" in value:
        out["Keyword"] = value["keyword"]
    if "settings" in value:
        import capo_securityhub.types.rule_group_source_stateful_rules_rule_options_settings_list

        out["Settings"] = (
            capo_securityhub.types.rule_group_source_stateful_rules_rule_options_settings_list._serialize_json(
                value["settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> RuleGroupSourceStatefulRulesOptionsDetails:
    out: RuleGroupSourceStatefulRulesOptionsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Keyword") is not None:
        out["keyword"] = data["Keyword"]
    if data.get("Settings") is not None:
        import capo_securityhub.types.rule_group_source_stateful_rules_rule_options_settings_list

        out["settings"] = (
            capo_securityhub.types.rule_group_source_stateful_rules_rule_options_settings_list._deserialize_json(
                data["Settings"]
            )
        )
    return out

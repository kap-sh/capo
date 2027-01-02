"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.rule_group_source
    import capo_securityhub.types.rule_group_variables


class RuleGroupDetails(TypedDict, closed=True):
    rule_variables: NotRequired[
        "capo_securityhub.types.rule_group_variables.RuleGroupVariables"
    ]
    """<p>Additional settings to use in the specified rules.</p>"""
    rules_source: NotRequired[
        "capo_securityhub.types.rule_group_source.RuleGroupSource"
    ]
    """<p>The rules and actions for the rule group.</p> <p>For stateful rule groups, can contain <code>RulesString</code>, <code>RulesSourceList</code>, or <code>StatefulRules</code>.</p> <p>For stateless rule groups, contains <code>StatelessRulesAndCustomActions</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuleGroupDetails) -> dict:
    out: dict = {}
    if "rule_variables" in value:
        import capo_securityhub.types.rule_group_variables

        out["RuleVariables"] = (
            capo_securityhub.types.rule_group_variables._serialize_json(
                value["rule_variables"]
            )
        )
    if "rules_source" in value:
        import capo_securityhub.types.rule_group_source

        out["RulesSource"] = capo_securityhub.types.rule_group_source._serialize_json(
            value["rules_source"]
        )
    return out


def _deserialize_json(data: dict) -> RuleGroupDetails:
    out: RuleGroupDetails = {}  # type: ignore[typeddict-item]
    if data.get("RuleVariables") is not None:
        import capo_securityhub.types.rule_group_variables

        out["rule_variables"] = (
            capo_securityhub.types.rule_group_variables._deserialize_json(
                data["RuleVariables"]
            )
        )
    if data.get("RulesSource") is not None:
        import capo_securityhub.types.rule_group_source

        out["rules_source"] = (
            capo_securityhub.types.rule_group_source._deserialize_json(
                data["RulesSource"]
            )
        )
    return out

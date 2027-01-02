"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyRuleReportMap``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_definition_rule_id
    import capo_bedrock.types.automated_reasoning_policy_rule_report

AutomatedReasoningPolicyRuleReportMap: TypeAlias = dict[
    "capo_bedrock.types.automated_reasoning_policy_definition_rule_id.AutomatedReasoningPolicyDefinitionRuleId",
    "capo_bedrock.types.automated_reasoning_policy_rule_report.AutomatedReasoningPolicyRuleReport",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomatedReasoningPolicyRuleReportMap:
    out: AutomatedReasoningPolicyRuleReportMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock.types.automated_reasoning_policy_rule_report

        out[key] = (
            capo_bedrock.types.automated_reasoning_policy_rule_report._deserialize_json(
                value
            )
        )
    return out


def _redact_sensitive(value: AutomatedReasoningPolicyRuleReportMap) -> dict[str, Any]:
    import capo_bedrock.types.automated_reasoning_policy_rule_report

    return {
        key: capo_bedrock.types.automated_reasoning_policy_rule_report._redact_sensitive(
            item
        )
        for key, item in value.items()
    }

"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#OnlineEvaluationConfigSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.online_evaluation_config_summary

OnlineEvaluationConfigSummaryList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.online_evaluation_config_summary.OnlineEvaluationConfigSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OnlineEvaluationConfigSummaryList:
    import capo_bedrock_agentcore_control.types.online_evaluation_config_summary

    out: OnlineEvaluationConfigSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.online_evaluation_config_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: OnlineEvaluationConfigSummaryList) -> list[Any]:
    import capo_bedrock_agentcore_control.types.online_evaluation_config_summary

    return [
        capo_bedrock_agentcore_control.types.online_evaluation_config_summary._redact_sensitive(
            item
        )
        for item in value
    ]

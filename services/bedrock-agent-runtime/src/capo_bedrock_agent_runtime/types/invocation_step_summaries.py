"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#InvocationStepSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.invocation_step_summary

InvocationStepSummaries: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.invocation_step_summary.InvocationStepSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InvocationStepSummaries:
    import capo_bedrock_agent_runtime.types.invocation_step_summary

    out: InvocationStepSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.invocation_step_summary._deserialize_json(
                item
            )
        )
    return out

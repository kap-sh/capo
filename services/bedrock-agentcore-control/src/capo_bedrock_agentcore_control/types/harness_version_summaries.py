"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessVersionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_version_summary

HarnessVersionSummaries: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.harness_version_summary.HarnessVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HarnessVersionSummaries:
    import capo_bedrock_agentcore_control.types.harness_version_summary

    out: HarnessVersionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.harness_version_summary._deserialize_json(
                item
            )
        )
    return out

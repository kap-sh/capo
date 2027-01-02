"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ABTestSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.ab_test_summary

ABTestSummaryList: TypeAlias = list[
    "capo_bedrock_agentcore.types.ab_test_summary.ABTestSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ABTestSummaryList:
    import capo_bedrock_agentcore.types.ab_test_summary

    out: ABTestSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore.types.ab_test_summary._deserialize_json(item))
    return out

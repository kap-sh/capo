"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#RecommendedActionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.recommended_action_summary

RecommendedActionSummaries: TypeAlias = list[
    "capo_compute_optimizer_automation.types.recommended_action_summary.RecommendedActionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecommendedActionSummaries:
    import capo_compute_optimizer_automation.types.recommended_action_summary

    out: RecommendedActionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.recommended_action_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RecommendedActionSummaries:
    import capo_compute_optimizer_automation.types.recommended_action_summary

    out: RecommendedActionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.recommended_action_summary._deserialize_cbor(
                item
            )
        )
    return out

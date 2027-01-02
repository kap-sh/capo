"""Generated from Smithy shape ``com.amazonaws.kendraranking#RescoreExecutionPlanSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra_ranking.types.rescore_execution_plan_summary

RescoreExecutionPlanSummaryList: TypeAlias = list[
    "capo_kendra_ranking.types.rescore_execution_plan_summary.RescoreExecutionPlanSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RescoreExecutionPlanSummaryList:
    import capo_kendra_ranking.types.rescore_execution_plan_summary

    out: RescoreExecutionPlanSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra_ranking.types.rescore_execution_plan_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RescoreExecutionPlanSummaryList:
    import capo_kendra_ranking.types.rescore_execution_plan_summary

    out: RescoreExecutionPlanSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra_ranking.types.rescore_execution_plan_summary._deserialize_cbor(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAIWorkloadConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_workload_config_summary_list
    import capo_sagemaker.types.next_token


class ListAIWorkloadConfigsResponse(TypedDict, closed=True):
    ai_workload_configs: NotRequired[
        "capo_sagemaker.types.ai_workload_config_summary_list.AIWorkloadConfigSummaryList"
    ]
    """<p>An array of <code>AIWorkloadConfigSummary</code> objects, one for each AI workload configuration that matches the specified filters.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon SageMaker AI returns this token. To retrieve the next set of configurations, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAIWorkloadConfigsResponse:
    out: ListAIWorkloadConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AIWorkloadConfigs") is not None:
        import capo_sagemaker.types.ai_workload_config_summary_list

        out["ai_workload_configs"] = (
            capo_sagemaker.types.ai_workload_config_summary_list._deserialize_aws_json_1_1(
                data["AIWorkloadConfigs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

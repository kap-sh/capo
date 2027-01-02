"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListClusterSchedulerConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_scheduler_config_summary_list
    import capo_sagemaker.types.next_token


class ListClusterSchedulerConfigsResponse(TypedDict, closed=True):
    cluster_scheduler_config_summaries: NotRequired[
        "capo_sagemaker.types.cluster_scheduler_config_summary_list.ClusterSchedulerConfigSummaryList"
    ]
    """<p>Summaries of the cluster policies.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListClusterSchedulerConfigsResponse:
    out: ListClusterSchedulerConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterSchedulerConfigSummaries") is not None:
        import capo_sagemaker.types.cluster_scheduler_config_summary_list

        out["cluster_scheduler_config_summaries"] = (
            capo_sagemaker.types.cluster_scheduler_config_summary_list._deserialize_aws_json_1_1(
                data["ClusterSchedulerConfigSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

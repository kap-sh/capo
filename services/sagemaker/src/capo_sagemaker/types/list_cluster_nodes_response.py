"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListClusterNodesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_node_summaries
    import capo_sagemaker.types.next_token


class ListClusterNodesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>The next token specified for listing instances in a SageMaker HyperPod cluster.</p>"""
    cluster_node_summaries: NotRequired[
        "capo_sagemaker.types.cluster_node_summaries.ClusterNodeSummaries"
    ]
    """<p>The summaries of listed instances in a SageMaker HyperPod cluster</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListClusterNodesResponse:
    out: ListClusterNodesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ClusterNodeSummaries") is not None:
        import capo_sagemaker.types.cluster_node_summaries

        out["cluster_node_summaries"] = (
            capo_sagemaker.types.cluster_node_summaries._deserialize_aws_json_1_1(
                data["ClusterNodeSummaries"]
            )
        )
    return out

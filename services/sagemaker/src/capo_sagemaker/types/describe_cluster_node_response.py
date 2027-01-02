"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeClusterNodeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_node_details


class DescribeClusterNodeResponse(TypedDict, closed=True):
    node_details: NotRequired[
        "capo_sagemaker.types.cluster_node_details.ClusterNodeDetails"
    ]
    """<p>The details of the SageMaker HyperPod cluster node.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeClusterNodeResponse:
    out: DescribeClusterNodeResponse = {}  # type: ignore[typeddict-item]
    if data.get("NodeDetails") is not None:
        import capo_sagemaker.types.cluster_node_details

        out["node_details"] = (
            capo_sagemaker.types.cluster_node_details._deserialize_aws_json_1_1(
                data["NodeDetails"]
            )
        )
    return out

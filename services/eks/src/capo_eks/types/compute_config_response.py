"""Generated from Smithy shape ``com.amazonaws.eks#ComputeConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_boolean
    import capo_eks.types.string
    import capo_eks.types.string_list


class ComputeConfigResponse(TypedDict, closed=True):
    enabled: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>Indicates if the compute capability is enabled on your EKS Auto Mode cluster. If the compute capability is enabled, EKS Auto Mode will create and delete EC2 Managed Instances in your Amazon Web Services account.</p>"""
    node_pools: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>Indicates the current configuration of node pools in your EKS Auto Mode cluster. For more information, see EKS Auto Mode Node Pools in the <i>Amazon EKS User Guide</i>.</p>"""
    node_role_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The ARN of the IAM Role EKS will assign to EC2 Managed Instances in your EKS Auto Mode cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComputeConfigResponse:
    out: ComputeConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    if data.get("nodePools") is not None:
        import capo_eks.types.string_list

        out["node_pools"] = capo_eks.types.string_list._deserialize_json(
            data["nodePools"]
        )
    if data.get("nodeRoleArn") is not None:
        out["node_role_arn"] = data["nodeRoleArn"]
    return out

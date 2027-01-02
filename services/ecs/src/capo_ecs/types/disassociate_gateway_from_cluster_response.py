"""Generated from Smithy shape ``com.amazonaws.ecs#DisassociateGatewayFromClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.gateway_cluster_association_status
    import capo_ecs.types.string


class DisassociateGatewayFromClusterResponse(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the gateway.</p>"""
    cluster_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    status: NotRequired[
        "capo_ecs.types.gateway_cluster_association_status.GatewayClusterAssociationStatus"
    ]
    """<p>The status of the association. After a successful request, the status is <code>DISASSOCIATING</code> until all routes are removed, after which the association is deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateGatewayFromClusterResponse:
    out: DisassociateGatewayFromClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("gatewayArn") is not None:
        out["gateway_arn"] = data["gatewayArn"]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("status") is not None:
        import capo_ecs.types.gateway_cluster_association_status

        out["status"] = (
            capo_ecs.types.gateway_cluster_association_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    return out

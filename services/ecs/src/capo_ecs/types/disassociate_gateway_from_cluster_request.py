"""Generated from Smithy shape ``com.amazonaws.ecs#DisassociateGatewayFromClusterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class DisassociateGatewayFromClusterRequest(TypedDict, closed=True):
    gateway: "capo_ecs.types.string.String"
    """<p>The name or Amazon Resource Name (ARN) of the gateway to disassociate.</p>"""
    cluster: "capo_ecs.types.string.String"
    """<p>The name or Amazon Resource Name (ARN) of the cluster to disassociate the gateway from.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateGatewayFromClusterRequest) -> dict:
    out: dict = {}
    out["gateway"] = value["gateway"]
    out["cluster"] = value["cluster"]
    return out

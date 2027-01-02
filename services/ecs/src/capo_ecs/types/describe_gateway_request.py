"""Generated from Smithy shape ``com.amazonaws.ecs#DescribeGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class DescribeGatewayRequest(TypedDict, closed=True):
    gateway: "capo_ecs.types.string.String"
    """<p>The name or Amazon Resource Name (ARN) of the gateway to describe.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeGatewayRequest) -> dict:
    out: dict = {}
    out["gateway"] = value["gateway"]
    return out

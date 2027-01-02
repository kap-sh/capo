"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DescribeFlowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.flow_arn


class DescribeFlowRequest(TypedDict, closed=True):
    flow_arn: "capo_mediaconnect.types.flow_arn.FlowArn"
    """<p> The ARN of the flow that you want to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeFlowRequest) -> dict:
    out: dict = {}
    return out

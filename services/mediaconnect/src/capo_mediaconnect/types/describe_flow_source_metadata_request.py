"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DescribeFlowSourceMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.flow_arn


class DescribeFlowSourceMetadataRequest(TypedDict, closed=True):
    flow_arn: "capo_mediaconnect.types.flow_arn.FlowArn"
    """<p> The Amazon Resource Name (ARN) of the flow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeFlowSourceMetadataRequest) -> dict:
    out: dict = {}
    return out

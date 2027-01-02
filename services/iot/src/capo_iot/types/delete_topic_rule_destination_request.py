"""Generated from Smithy shape ``com.amazonaws.iot#DeleteTopicRuleDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.aws_arn


class DeleteTopicRuleDestinationRequest(TypedDict, closed=True):
    arn: "capo_iot.types.aws_arn.AwsArn"
    """<p>The ARN of the topic rule destination to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTopicRuleDestinationRequest) -> dict:
    out: dict = {}
    return out

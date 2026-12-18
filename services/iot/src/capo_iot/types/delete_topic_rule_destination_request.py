"""Generated from Smithy shape ``com.amazonaws.iot#DeleteTopicRuleDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.aws_arn


class DeleteTopicRuleDestinationRequest(TypedDict, closed=True):
    arn: "capo_iot.types.aws_arn.AwsArn"
    """<p>The ARN of the topic rule destination to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteTopicRuleDestinationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteTopicRuleDestinationRequest:
    out: DeleteTopicRuleDestinationRequest = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out

"""Generated from Smithy shape ``com.amazonaws.devopsguru#SnsChannelConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.topic_arn


class SnsChannelConfig(TypedDict, closed=True):
    topic_arn: NotRequired["capo_devops_guru.types.topic_arn.TopicArn"]
    """<p> The Amazon Resource Name (ARN) of an Amazon Simple Notification Service topic. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SnsChannelConfig) -> dict:
    out: dict = {}
    if "topic_arn" in value:
        out["TopicArn"] = value["topic_arn"]
    return out


def _deserialize_json(data: dict) -> SnsChannelConfig:
    out: SnsChannelConfig = {}  # type: ignore[typeddict-item]
    if data.get("TopicArn") is not None:
        out["topic_arn"] = data["TopicArn"]
    return out

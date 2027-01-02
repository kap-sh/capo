"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateTopicResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.topic_state


class UpdateTopicResponse(TypedDict, closed=True):
    topic_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the topic.</p>"""
    topic_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The name of the topic whose configuration was updated.</p>"""
    status: NotRequired["capo_kafka.types.topic_state.TopicState"]
    """<p>The status of the topic update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateTopicResponse:
    out: UpdateTopicResponse = {}  # type: ignore[typeddict-item]
    if data.get("topicArn") is not None:
        out["topic_arn"] = data["topicArn"]
    if data.get("topicName") is not None:
        out["topic_name"] = data["topicName"]
    if data.get("status") is not None:
        import capo_kafka.types.topic_state

        out["status"] = capo_kafka.types.topic_state._deserialize_json(data["status"])
    return out

"""Generated from Smithy shape ``com.amazonaws.sns#DeleteTopicInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.topic_arn


class DeleteTopicInput(TypedDict, closed=True):
    topic_arn: "capo_sns.types.topic_arn.topicARN"
    """<p>The ARN of the topic you want to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteTopicInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TopicArn", str(value["topic_arn"])))

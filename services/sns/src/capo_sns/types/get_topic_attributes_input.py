"""Generated from Smithy shape ``com.amazonaws.sns#GetTopicAttributesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.topic_arn


class GetTopicAttributesInput(TypedDict, closed=True):
    topic_arn: "capo_sns.types.topic_arn.topicARN"
    """<p>The ARN of the topic whose properties you want to get.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetTopicAttributesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TopicArn", str(value["topic_arn"])))

"""Generated from Smithy shape ``com.amazonaws.sns#ListSubscriptionsByTopicInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sns.types.next_token
    import capo_sns.types.topic_arn


class ListSubscriptionsByTopicInput(TypedDict, closed=True):
    topic_arn: "capo_sns.types.topic_arn.topicARN"
    """<p>The ARN of the topic for which you wish to find subscriptions.</p>"""
    next_token: NotRequired["capo_sns.types.next_token.nextToken"]
    """<p>Token returned by the previous <code>ListSubscriptionsByTopic</code> request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListSubscriptionsByTopicInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TopicArn", str(value["topic_arn"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))

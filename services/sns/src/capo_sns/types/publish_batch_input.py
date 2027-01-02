"""Generated from Smithy shape ``com.amazonaws.sns#PublishBatchInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.publish_batch_request_entry_list
    import capo_sns.types.topic_arn


class PublishBatchInput(TypedDict, closed=True):
    topic_arn: "capo_sns.types.topic_arn.topicARN"
    """<p>The Amazon resource name (ARN) of the topic you want to batch publish to.</p>"""
    publish_batch_request_entries: (
        "capo_sns.types.publish_batch_request_entry_list.PublishBatchRequestEntryList"
    )
    """<p>A list of <code>PublishBatch</code> request entries to be sent to the SNS topic.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: PublishBatchInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TopicArn", str(value["topic_arn"])))
    import capo_sns.types.publish_batch_request_entry_list

    capo_sns.types.publish_batch_request_entry_list._serialize_query(
        value["publish_batch_request_entries"],
        pairs,
        f"{key_prefix}PublishBatchRequestEntries",
    )

"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeTopicPartitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_topic_partition_info
    import capo_kafka.types.__string


class DescribeTopicPartitionsResponse(TypedDict, closed=True):
    partitions: NotRequired[
        "capo_kafka.types.__list_of_topic_partition_info.__listOfTopicPartitionInfo"
    ]
    """<p>The list of partition information for the topic.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The paginated results marker. When the result of a DescribeTopicPartitions operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTopicPartitionsResponse:
    out: DescribeTopicPartitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("partitions") is not None:
        import capo_kafka.types.__list_of_topic_partition_info

        out["partitions"] = (
            capo_kafka.types.__list_of_topic_partition_info._deserialize_json(
                data["partitions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

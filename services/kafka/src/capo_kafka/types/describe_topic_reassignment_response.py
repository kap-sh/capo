"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeTopicReassignmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__list_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.__string_max2048
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.error_info
    import capo_kafka.types.topic_reassignment_status


class DescribeTopicReassignmentResponse(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_kafka.types.__string_max2048.__stringMax2048"]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    completed_topics: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Number of topics fully migrated to the target broker type.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>When the operation was created.</p>"""
    error_info: NotRequired["capo_kafka.types.error_info.ErrorInfo"]
    """<p>Error details. Present only when status is FAILED.</p>"""
    last_update_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>Last time the status or progress counters were updated.</p>"""
    migrated_partitions: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Number of partitions confirmed on the target broker type.</p>"""
    status: NotRequired[
        "capo_kafka.types.topic_reassignment_status.TopicReassignmentStatus"
    ]
    """<p>The current status of the reassignment operation.</p>"""
    target_instance_type: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The target broker instance type for this reassignment.</p>"""
    topic_reassignment_operation_arn: NotRequired[
        "capo_kafka.types.__string_max2048.__stringMax2048"
    ]
    """<p>The Amazon Resource Name (ARN) of the topic reassignment operation.</p>"""
    topics_to_exclude: NotRequired[
        "capo_kafka.types.__list_of__string.__listOf__string"
    ]
    """<p>The original exclude patterns provided in the request.</p>"""
    topics_to_include: NotRequired[
        "capo_kafka.types.__list_of__string.__listOf__string"
    ]
    """<p>The original include patterns provided in the request.</p>"""
    total_partitions: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Total number of partitions across all matched topics.</p>"""
    total_topics: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Total number of topics matching the selector at resolution time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTopicReassignmentResponse:
    out: DescribeTopicReassignmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("completedTopics") is not None:
        out["completed_topics"] = data["completedTopics"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("errorInfo") is not None:
        import capo_kafka.types.error_info

        out["error_info"] = capo_kafka.types.error_info._deserialize_json(
            data["errorInfo"]
        )
    if data.get("lastUpdateTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["last_update_time"] = (
            capo_kafka.types.__timestamp_iso8601._deserialize_json(
                data["lastUpdateTime"]
            )
        )
    if data.get("migratedPartitions") is not None:
        out["migrated_partitions"] = data["migratedPartitions"]
    if data.get("status") is not None:
        import capo_kafka.types.topic_reassignment_status

        out["status"] = capo_kafka.types.topic_reassignment_status._deserialize_json(
            data["status"]
        )
    if data.get("targetInstanceType") is not None:
        out["target_instance_type"] = data["targetInstanceType"]
    if data.get("topicReassignmentOperationArn") is not None:
        out["topic_reassignment_operation_arn"] = data["topicReassignmentOperationArn"]
    if data.get("topicsToExclude") is not None:
        import capo_kafka.types.__list_of__string

        out["topics_to_exclude"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["topicsToExclude"]
        )
    if data.get("topicsToInclude") is not None:
        import capo_kafka.types.__list_of__string

        out["topics_to_include"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["topicsToInclude"]
        )
    if data.get("totalPartitions") is not None:
        out["total_partitions"] = data["totalPartitions"]
    if data.get("totalTopics") is not None:
        out["total_topics"] = data["totalTopics"]
    return out

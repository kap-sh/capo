"""Generated from Smithy shape ``com.amazonaws.kafka#TopicReassignmentInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__string
    import capo_kafka.types.__string_max2048
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.topic_reassignment_status


class TopicReassignmentInfo(TypedDict, closed=True):
    completed_topics: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Number of topics fully migrated.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>When the operation was created.</p>"""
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
    total_topics: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Total number of topics matching the selector.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TopicReassignmentInfo) -> dict:
    out: dict = {}
    if "completed_topics" in value:
        out["completedTopics"] = value["completed_topics"]
    if "creation_time" in value:
        import capo_kafka.types.__timestamp_iso8601

        out["creationTime"] = capo_kafka.types.__timestamp_iso8601.serialize_json(
            value["creation_time"]
        )
    if "status" in value:
        import capo_kafka.types.topic_reassignment_status

        out["status"] = capo_kafka.types.topic_reassignment_status.serialize_json(
            value["status"]
        )
    if "target_instance_type" in value:
        out["targetInstanceType"] = value["target_instance_type"]
    if "topic_reassignment_operation_arn" in value:
        out["topicReassignmentOperationArn"] = value["topic_reassignment_operation_arn"]
    if "total_topics" in value:
        out["totalTopics"] = value["total_topics"]
    return out


def deserialize_json(data: dict) -> TopicReassignmentInfo:
    out: TopicReassignmentInfo = {}  # type: ignore[typeddict-item]
    if data.get("completedTopics") is not None:
        out["completed_topics"] = data["completedTopics"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601.deserialize_json(
            data["creationTime"]
        )
    if data.get("status") is not None:
        import capo_kafka.types.topic_reassignment_status

        out["status"] = capo_kafka.types.topic_reassignment_status.deserialize_json(
            data["status"]
        )
    if data.get("targetInstanceType") is not None:
        out["target_instance_type"] = data["targetInstanceType"]
    if data.get("topicReassignmentOperationArn") is not None:
        out["topic_reassignment_operation_arn"] = data["topicReassignmentOperationArn"]
    if data.get("totalTopics") is not None:
        out["total_topics"] = data["totalTopics"]
    return out

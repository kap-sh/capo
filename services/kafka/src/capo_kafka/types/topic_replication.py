"""Generated from Smithy shape ``com.amazonaws.kafka#TopicReplication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean
    import capo_kafka.types.__list_of__string_max249
    import capo_kafka.types.replication_starting_position
    import capo_kafka.types.replication_topic_name_configuration


class TopicReplication(TypedDict, closed=True):
    copy_access_control_lists_for_topics: NotRequired[
        "capo_kafka.types.__boolean.__boolean"
    ]
    """<p>Whether to periodically configure remote topic ACLs to match their corresponding upstream topics.</p>"""
    copy_topic_configurations: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Whether to periodically configure remote topics to match their corresponding upstream topics.</p>"""
    detect_and_copy_new_topics: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Whether to periodically check for new topics and partitions.</p>"""
    starting_position: NotRequired[
        "capo_kafka.types.replication_starting_position.ReplicationStartingPosition"
    ]
    """<p>Configuration for specifying the position in the topics to start replicating from.</p>"""
    topic_name_configuration: NotRequired[
        "capo_kafka.types.replication_topic_name_configuration.ReplicationTopicNameConfiguration"
    ]
    """<p>Configuration for specifying replicated topic names should be the same as their corresponding upstream topics or prefixed with source cluster alias.</p>"""
    topics_to_exclude: NotRequired[
        "capo_kafka.types.__list_of__string_max249.__listOf__stringMax249"
    ]
    """<p>List of regular expression patterns indicating the topics that should not be replicated.</p>"""
    topics_to_replicate: NotRequired[
        "capo_kafka.types.__list_of__string_max249.__listOf__stringMax249"
    ]
    """<p>List of regular expression patterns indicating the topics to copy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TopicReplication) -> dict:
    out: dict = {}
    if "copy_access_control_lists_for_topics" in value:
        out["copyAccessControlListsForTopics"] = value[
            "copy_access_control_lists_for_topics"
        ]
    if "copy_topic_configurations" in value:
        out["copyTopicConfigurations"] = value["copy_topic_configurations"]
    if "detect_and_copy_new_topics" in value:
        out["detectAndCopyNewTopics"] = value["detect_and_copy_new_topics"]
    if "starting_position" in value:
        import capo_kafka.types.replication_starting_position

        out["startingPosition"] = (
            capo_kafka.types.replication_starting_position._serialize_json(
                value["starting_position"]
            )
        )
    if "topic_name_configuration" in value:
        import capo_kafka.types.replication_topic_name_configuration

        out["topicNameConfiguration"] = (
            capo_kafka.types.replication_topic_name_configuration._serialize_json(
                value["topic_name_configuration"]
            )
        )
    if "topics_to_exclude" in value:
        import capo_kafka.types.__list_of__string_max249

        out["topicsToExclude"] = (
            capo_kafka.types.__list_of__string_max249._serialize_json(
                value["topics_to_exclude"]
            )
        )
    if "topics_to_replicate" in value:
        import capo_kafka.types.__list_of__string_max249

        out["topicsToReplicate"] = (
            capo_kafka.types.__list_of__string_max249._serialize_json(
                value["topics_to_replicate"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TopicReplication:
    out: TopicReplication = {}  # type: ignore[typeddict-item]
    if data.get("copyAccessControlListsForTopics") is not None:
        out["copy_access_control_lists_for_topics"] = data[
            "copyAccessControlListsForTopics"
        ]
    if data.get("copyTopicConfigurations") is not None:
        out["copy_topic_configurations"] = data["copyTopicConfigurations"]
    if data.get("detectAndCopyNewTopics") is not None:
        out["detect_and_copy_new_topics"] = data["detectAndCopyNewTopics"]
    if data.get("startingPosition") is not None:
        import capo_kafka.types.replication_starting_position

        out["starting_position"] = (
            capo_kafka.types.replication_starting_position._deserialize_json(
                data["startingPosition"]
            )
        )
    if data.get("topicNameConfiguration") is not None:
        import capo_kafka.types.replication_topic_name_configuration

        out["topic_name_configuration"] = (
            capo_kafka.types.replication_topic_name_configuration._deserialize_json(
                data["topicNameConfiguration"]
            )
        )
    if data.get("topicsToExclude") is not None:
        import capo_kafka.types.__list_of__string_max249

        out["topics_to_exclude"] = (
            capo_kafka.types.__list_of__string_max249._deserialize_json(
                data["topicsToExclude"]
            )
        )
    if data.get("topicsToReplicate") is not None:
        import capo_kafka.types.__list_of__string_max249

        out["topics_to_replicate"] = (
            capo_kafka.types.__list_of__string_max249._deserialize_json(
                data["topicsToReplicate"]
            )
        )
    return out

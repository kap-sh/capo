"""Generated from Smithy shape ``com.amazonaws.kafka#TopicReplicationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean
    import capo_kafka.types.__list_of__string_max249


class TopicReplicationUpdate(TypedDict, closed=True):
    copy_access_control_lists_for_topics: NotRequired[
        "capo_kafka.types.__boolean.__boolean"
    ]
    """<p>Whether to periodically configure remote topic ACLs to match their corresponding upstream topics.</p>"""
    copy_topic_configurations: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Whether to periodically configure remote topics to match their corresponding upstream topics.</p>"""
    detect_and_copy_new_topics: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Whether to periodically check for new topics and partitions.</p>"""
    topics_to_exclude: NotRequired[
        "capo_kafka.types.__list_of__string_max249.__listOf__stringMax249"
    ]
    """<p>List of regular expression patterns indicating the topics that should not be replicated.</p>"""
    topics_to_replicate: NotRequired[
        "capo_kafka.types.__list_of__string_max249.__listOf__stringMax249"
    ]
    """<p>List of regular expression patterns indicating the topics to copy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TopicReplicationUpdate) -> dict:
    out: dict = {}
    if "copy_access_control_lists_for_topics" in value:
        out["copyAccessControlListsForTopics"] = value[
            "copy_access_control_lists_for_topics"
        ]
    if "copy_topic_configurations" in value:
        out["copyTopicConfigurations"] = value["copy_topic_configurations"]
    if "detect_and_copy_new_topics" in value:
        out["detectAndCopyNewTopics"] = value["detect_and_copy_new_topics"]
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

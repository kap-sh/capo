"""Generated from Smithy shape ``com.amazonaws.kafka#ReplicationTopicNameConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.replication_topic_name_configuration_type


class ReplicationTopicNameConfiguration(TypedDict, closed=True):
    type: NotRequired[
        "capo_kafka.types.replication_topic_name_configuration_type.ReplicationTopicNameConfigurationType"
    ]
    """<p>The type of replicated topic name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReplicationTopicNameConfiguration) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_kafka.types.replication_topic_name_configuration_type

        out["type"] = (
            capo_kafka.types.replication_topic_name_configuration_type._serialize_json(
                value["type"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ReplicationTopicNameConfiguration:
    out: ReplicationTopicNameConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_kafka.types.replication_topic_name_configuration_type

        out["type"] = (
            capo_kafka.types.replication_topic_name_configuration_type._deserialize_json(
                data["type"]
            )
        )
    return out

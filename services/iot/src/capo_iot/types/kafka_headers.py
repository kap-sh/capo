"""Generated from Smithy shape ``com.amazonaws.iot#KafkaHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.kafka_action_header

KafkaHeaders: TypeAlias = list["capo_iot.types.kafka_action_header.KafkaActionHeader"]


# --- restJson1 ser/de ---
def _serialize_json(value: KafkaHeaders) -> list:
    import capo_iot.types.kafka_action_header

    out: list = []
    for item in value:
        out.append(capo_iot.types.kafka_action_header._serialize_json(item))
    return out


def _deserialize_json(data: list) -> KafkaHeaders:
    import capo_iot.types.kafka_action_header

    out: KafkaHeaders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.kafka_action_header._deserialize_json(item))
    return out

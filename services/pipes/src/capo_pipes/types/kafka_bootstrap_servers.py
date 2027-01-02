"""Generated from Smithy shape ``com.amazonaws.pipes#KafkaBootstrapServers``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_pipes.types.endpoint_string

KafkaBootstrapServers: TypeAlias = list[
    "capo_pipes.types.endpoint_string.EndpointString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KafkaBootstrapServers) -> list:
    return list(value)


def _deserialize_json(data: list) -> KafkaBootstrapServers:
    return [item for item in data if item is not None]


def _redact_sensitive(value: KafkaBootstrapServers) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)

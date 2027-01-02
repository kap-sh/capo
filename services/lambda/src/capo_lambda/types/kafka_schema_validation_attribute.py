"""Generated from Smithy shape ``com.amazonaws.lambda#KafkaSchemaValidationAttribute``."""

from typing import Literal, TypeAlias, cast

KafkaSchemaValidationAttribute: TypeAlias = Literal[
    "KEY",
    "VALUE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KafkaSchemaValidationAttribute) -> str:
    return value


def _deserialize_json(data: str) -> KafkaSchemaValidationAttribute:
    return cast(KafkaSchemaValidationAttribute, data)

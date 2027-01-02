"""Generated from Smithy shape ``com.amazonaws.lambda#KafkaSchemaValidationConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.kafka_schema_validation_config

KafkaSchemaValidationConfigList: TypeAlias = list[
    "capo_lambda.types.kafka_schema_validation_config.KafkaSchemaValidationConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KafkaSchemaValidationConfigList) -> list:
    import capo_lambda.types.kafka_schema_validation_config

    out: list = []
    for item in value:
        out.append(
            capo_lambda.types.kafka_schema_validation_config._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> KafkaSchemaValidationConfigList:
    import capo_lambda.types.kafka_schema_validation_config

    out: KafkaSchemaValidationConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lambda.types.kafka_schema_validation_config._deserialize_json(item)
        )
    return out

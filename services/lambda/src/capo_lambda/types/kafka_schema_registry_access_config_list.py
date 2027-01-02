"""Generated from Smithy shape ``com.amazonaws.lambda#KafkaSchemaRegistryAccessConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.kafka_schema_registry_access_config

KafkaSchemaRegistryAccessConfigList: TypeAlias = list[
    "capo_lambda.types.kafka_schema_registry_access_config.KafkaSchemaRegistryAccessConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KafkaSchemaRegistryAccessConfigList) -> list:
    import capo_lambda.types.kafka_schema_registry_access_config

    out: list = []
    for item in value:
        out.append(
            capo_lambda.types.kafka_schema_registry_access_config._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> KafkaSchemaRegistryAccessConfigList:
    import capo_lambda.types.kafka_schema_registry_access_config

    out: KafkaSchemaRegistryAccessConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lambda.types.kafka_schema_registry_access_config._deserialize_json(
                item
            )
        )
    return out

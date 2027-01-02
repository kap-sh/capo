"""Generated from Smithy shape ``com.amazonaws.ecs#ProxyConfigurationProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.key_value_pair

ProxyConfigurationProperties: TypeAlias = list[
    "capo_ecs.types.key_value_pair.KeyValuePair"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProxyConfigurationProperties) -> list:
    import capo_ecs.types.key_value_pair

    out: list = []
    for item in value:
        out.append(capo_ecs.types.key_value_pair._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ProxyConfigurationProperties:
    import capo_ecs.types.key_value_pair

    out: ProxyConfigurationProperties = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.key_value_pair._deserialize_aws_json_1_1(item))
    return out

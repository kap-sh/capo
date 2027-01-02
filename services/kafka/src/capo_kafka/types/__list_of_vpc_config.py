"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfVpcConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.vpc_config

__listOfVpcConfig: TypeAlias = list["capo_kafka.types.vpc_config.VpcConfig"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfVpcConfig) -> list:
    import capo_kafka.types.vpc_config

    out: list = []
    for item in value:
        out.append(capo_kafka.types.vpc_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfVpcConfig:
    import capo_kafka.types.vpc_config

    out: __listOfVpcConfig = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.vpc_config._deserialize_json(item))
    return out

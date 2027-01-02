"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#EncoderConfigurationArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.encoder_configuration_arn

EncoderConfigurationArnList: TypeAlias = list[
    "capo_ivs_realtime.types.encoder_configuration_arn.EncoderConfigurationArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EncoderConfigurationArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EncoderConfigurationArnList:
    return [item for item in data if item is not None]

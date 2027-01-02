"""Generated from Smithy shape ``com.amazonaws.transcribe#ChannelDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.channel_definition

ChannelDefinitions: TypeAlias = list[
    "capo_transcribe.types.channel_definition.ChannelDefinition"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ChannelDefinitions) -> list:
    import capo_transcribe.types.channel_definition

    out: list = []
    for item in value:
        out.append(
            capo_transcribe.types.channel_definition._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ChannelDefinitions:
    import capo_transcribe.types.channel_definition

    out: ChannelDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.channel_definition._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ChannelDefinitions) -> list:
    import capo_transcribe.types.channel_definition

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.channel_definition._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ChannelDefinitions:
    import capo_transcribe.types.channel_definition

    out: ChannelDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.channel_definition._deserialize_cbor(item))
    return out

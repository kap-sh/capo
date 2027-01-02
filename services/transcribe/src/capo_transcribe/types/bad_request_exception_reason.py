"""Generated from Smithy shape ``com.amazonaws.transcribe#BadRequestExceptionReason``."""

from typing import Literal, TypeAlias, cast

BadRequestExceptionReason: TypeAlias = Literal[
    "audioTooLong",
    "audioTooShort",
    "unsupportedAudioFormat",
    "unsupportedChannelCount",
    "invalidAudio",
    "audioFileTooLarge",
    "mediaDownloadFailed",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> BadRequestExceptionReason:
    return cast(BadRequestExceptionReason, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> BadRequestExceptionReason:
    return cast(BadRequestExceptionReason, data)

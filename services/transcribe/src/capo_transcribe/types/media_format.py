"""Generated from Smithy shape ``com.amazonaws.transcribe#MediaFormat``."""

from typing import Literal, TypeAlias, cast

MediaFormat: TypeAlias = Literal[
    "mp3",
    "mp4",
    "wav",
    "flac",
    "ogg",
    "amr",
    "webm",
    "m4a",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MediaFormat) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> MediaFormat:
    return cast(MediaFormat, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MediaFormat) -> str:
    return value


def _deserialize_cbor(data: str) -> MediaFormat:
    return cast(MediaFormat, data)

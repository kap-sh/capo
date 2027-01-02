"""Generated from Smithy shape ``com.amazonaws.transcribe#SubtitleFormat``."""

from typing import Literal, TypeAlias, cast

SubtitleFormat: TypeAlias = Literal[
    "vtt",
    "srt",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubtitleFormat) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SubtitleFormat:
    return cast(SubtitleFormat, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SubtitleFormat) -> str:
    return value


def _deserialize_cbor(data: str) -> SubtitleFormat:
    return cast(SubtitleFormat, data)

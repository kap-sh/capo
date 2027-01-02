"""Generated from Smithy shape ``com.amazonaws.transcribe#SubtitleFileUris``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.uri

SubtitleFileUris: TypeAlias = list["capo_transcribe.types.uri.Uri"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubtitleFileUris:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SubtitleFileUris:
    return [item for item in data if item is not None]

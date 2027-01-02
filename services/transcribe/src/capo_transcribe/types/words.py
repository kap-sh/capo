"""Generated from Smithy shape ``com.amazonaws.transcribe#Words``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.word

Words: TypeAlias = list["capo_transcribe.types.word.Word"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Words) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Words) -> list:
    return list(value)

"""Generated from Smithy shape ``com.amazonaws.transcribe#Vocabularies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.vocabulary_info

Vocabularies: TypeAlias = list["capo_transcribe.types.vocabulary_info.VocabularyInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Vocabularies:
    import capo_transcribe.types.vocabulary_info

    out: Vocabularies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.vocabulary_info._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Vocabularies:
    import capo_transcribe.types.vocabulary_info

    out: Vocabularies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.vocabulary_info._deserialize_cbor(item))
    return out

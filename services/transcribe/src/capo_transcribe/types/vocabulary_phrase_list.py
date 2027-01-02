"""Generated from Smithy shape ``com.amazonaws.transcribe#VocabularyPhraseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.vocabulary_phrase

VocabularyPhraseList: TypeAlias = list[
    "capo_transcribe.types.vocabulary_phrase.VocabularyPhrase"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VocabularyPhraseList) -> list:
    import capo_transcribe.types.vocabulary_phrase

    out: list = []
    for item in value:
        out.append(
            capo_transcribe.types.vocabulary_phrase._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VocabularyPhraseList) -> list:
    import capo_transcribe.types.vocabulary_phrase

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.vocabulary_phrase._serialize_cbor(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.transcribe#VocabularyFilterEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.vocabulary_filter_entry

VocabularyFilterEntryList: TypeAlias = list[
    "capo_transcribe.types.vocabulary_filter_entry.VocabularyFilterEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VocabularyFilterEntryList) -> list:
    import capo_transcribe.types.vocabulary_filter_entry

    out: list = []
    for item in value:
        out.append(
            capo_transcribe.types.vocabulary_filter_entry._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VocabularyFilterEntryList) -> list:
    import capo_transcribe.types.vocabulary_filter_entry

    out: list = []
    for item in value:
        out.append(capo_transcribe.types.vocabulary_filter_entry._serialize_cbor(item))
    return out

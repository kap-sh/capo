"""Generated from Smithy shape ``com.amazonaws.transcribe#VocabularyFilterSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.vocabulary_filter_entry_list
    import capo_transcribe.types.vocabulary_filter_method


class VocabularyFilterSettings(TypedDict, closed=True):
    vocabulary_filter_method: (
        "capo_transcribe.types.vocabulary_filter_method.VocabularyFilterMethod"
    )
    """<p>Specify how you want your custom vocabulary filter applied to your transcript.</p> <p>To replace words with <code>***</code>, choose <code>mask</code>.</p> <p>To delete words, choose <code>remove</code>.</p> <p>To flag words without changing them, choose <code>tag</code>.</p>"""
    filters: (
        "capo_transcribe.types.vocabulary_filter_entry_list.VocabularyFilterEntryList"
    )
    """<p>Custom vocabulary filters, with one entry per language. In each entry, you can reference a custom vocabulary filter you created or provide words inline. All entries must use the same type, either all by name or all inline.</p> <p>If you specify <code>Language</code>, include exactly one entry, and its <code>Language</code> must match. If you use <code>LanguageDetectionMode</code>, you can include one entry for each language in <code>LanguageOptions</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VocabularyFilterSettings) -> dict:
    out: dict = {}
    import capo_transcribe.types.vocabulary_filter_method

    out["VocabularyFilterMethod"] = (
        capo_transcribe.types.vocabulary_filter_method._serialize_aws_json_1_1(
            value["vocabulary_filter_method"]
        )
    )
    import capo_transcribe.types.vocabulary_filter_entry_list

    out["Filters"] = (
        capo_transcribe.types.vocabulary_filter_entry_list._serialize_aws_json_1_1(
            value["filters"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VocabularyFilterSettings) -> dict:
    out: dict = {}
    import capo_transcribe.types.vocabulary_filter_method

    out["VocabularyFilterMethod"] = (
        capo_transcribe.types.vocabulary_filter_method._serialize_cbor(
            value["vocabulary_filter_method"]
        )
    )
    import capo_transcribe.types.vocabulary_filter_entry_list

    out["Filters"] = capo_transcribe.types.vocabulary_filter_entry_list._serialize_cbor(
        value["filters"]
    )
    return out

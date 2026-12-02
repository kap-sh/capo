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
def serialize_aws_json_1_1(value: VocabularyFilterSettings) -> dict:
    out: dict = {}
    import capo_transcribe.types.vocabulary_filter_method

    out["VocabularyFilterMethod"] = (
        capo_transcribe.types.vocabulary_filter_method.serialize_aws_json_1_1(
            value["vocabulary_filter_method"]
        )
    )
    import capo_transcribe.types.vocabulary_filter_entry_list

    out["Filters"] = (
        capo_transcribe.types.vocabulary_filter_entry_list.serialize_aws_json_1_1(
            value["filters"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> VocabularyFilterSettings:
    out: VocabularyFilterSettings = {}  # type: ignore[typeddict-item]
    if data.get("VocabularyFilterMethod") is not None:
        import capo_transcribe.types.vocabulary_filter_method

        out["vocabulary_filter_method"] = (
            capo_transcribe.types.vocabulary_filter_method.deserialize_aws_json_1_1(
                data["VocabularyFilterMethod"]
            )
        )
    else:
        import typing

        out["vocabulary_filter_method"] = typing.cast(
            "capo_transcribe.types.vocabulary_filter_method.VocabularyFilterMethod", ""
        )
    if data.get("Filters") is not None:
        import capo_transcribe.types.vocabulary_filter_entry_list

        out["filters"] = (
            capo_transcribe.types.vocabulary_filter_entry_list.deserialize_aws_json_1_1(
                data["Filters"]
            )
        )
    else:
        out["filters"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: VocabularyFilterSettings) -> dict:
    out: dict = {}
    import capo_transcribe.types.vocabulary_filter_method

    out["VocabularyFilterMethod"] = (
        capo_transcribe.types.vocabulary_filter_method.serialize_cbor(
            value["vocabulary_filter_method"]
        )
    )
    import capo_transcribe.types.vocabulary_filter_entry_list

    out["Filters"] = capo_transcribe.types.vocabulary_filter_entry_list.serialize_cbor(
        value["filters"]
    )
    return out


def deserialize_cbor(data: dict) -> VocabularyFilterSettings:
    out: VocabularyFilterSettings = {}  # type: ignore[typeddict-item]
    if data.get("VocabularyFilterMethod") is not None:
        import capo_transcribe.types.vocabulary_filter_method

        out["vocabulary_filter_method"] = (
            capo_transcribe.types.vocabulary_filter_method.deserialize_cbor(
                data["VocabularyFilterMethod"]
            )
        )
    else:
        import typing

        out["vocabulary_filter_method"] = typing.cast(
            "capo_transcribe.types.vocabulary_filter_method.VocabularyFilterMethod", ""
        )
    if data.get("Filters") is not None:
        import capo_transcribe.types.vocabulary_filter_entry_list

        out["filters"] = (
            capo_transcribe.types.vocabulary_filter_entry_list.deserialize_cbor(
                data["Filters"]
            )
        )
    else:
        out["filters"] = []
    return out

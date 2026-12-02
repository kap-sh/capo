"""Generated from Smithy shape ``com.amazonaws.transcribe#VocabularyFilterEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.sync_language
    import capo_transcribe.types.vocabulary_filter_name
    import capo_transcribe.types.words


class VocabularyFilterEntry(TypedDict, closed=True):
    language: "capo_transcribe.types.sync_language.SyncLanguage"
    """<p>The language this custom vocabulary filter applies to, as a base language code (for example, <code>en</code>). Each language can appear in only one entry.</p>"""
    vocabulary_filter_name: NotRequired[
        "capo_transcribe.types.vocabulary_filter_name.VocabularyFilterName"
    ]
    """<p>The name of a custom vocabulary filter you created. The filter's language must match this entry's <code>Language</code>.</p> <p>Vocabulary filter names are case sensitive.</p> <p>Include either <code>VocabularyFilterName</code> or <code>Words</code> in each entry, but not both.</p>"""
    words: NotRequired["capo_transcribe.types.words.Words"]
    """<p>The words to filter, provided inline. You don't need to create the vocabulary filter first.</p> <p>Include either <code>Words</code> or <code>VocabularyFilterName</code> in each entry, but not both.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: VocabularyFilterEntry) -> dict:
    out: dict = {}
    import capo_transcribe.types.sync_language

    out["Language"] = capo_transcribe.types.sync_language.serialize_aws_json_1_1(
        value["language"]
    )
    if "vocabulary_filter_name" in value:
        out["VocabularyFilterName"] = value["vocabulary_filter_name"]
    if "words" in value:
        import capo_transcribe.types.words

        out["Words"] = capo_transcribe.types.words.serialize_aws_json_1_1(
            value["words"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> VocabularyFilterEntry:
    out: VocabularyFilterEntry = {}  # type: ignore[typeddict-item]
    if data.get("Language") is not None:
        import capo_transcribe.types.sync_language

        out["language"] = capo_transcribe.types.sync_language.deserialize_aws_json_1_1(
            data["Language"]
        )
    else:
        import typing

        out["language"] = typing.cast(
            "capo_transcribe.types.sync_language.SyncLanguage", ""
        )
    if data.get("VocabularyFilterName") is not None:
        out["vocabulary_filter_name"] = data["VocabularyFilterName"]
    if data.get("Words") is not None:
        import capo_transcribe.types.words

        out["words"] = capo_transcribe.types.words.deserialize_aws_json_1_1(
            data["Words"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: VocabularyFilterEntry) -> dict:
    out: dict = {}
    import capo_transcribe.types.sync_language

    out["Language"] = capo_transcribe.types.sync_language.serialize_cbor(
        value["language"]
    )
    if "vocabulary_filter_name" in value:
        out["VocabularyFilterName"] = value["vocabulary_filter_name"]
    if "words" in value:
        import capo_transcribe.types.words

        out["Words"] = capo_transcribe.types.words.serialize_cbor(value["words"])
    return out


def deserialize_cbor(data: dict) -> VocabularyFilterEntry:
    out: VocabularyFilterEntry = {}  # type: ignore[typeddict-item]
    if data.get("Language") is not None:
        import capo_transcribe.types.sync_language

        out["language"] = capo_transcribe.types.sync_language.deserialize_cbor(
            data["Language"]
        )
    else:
        import typing

        out["language"] = typing.cast(
            "capo_transcribe.types.sync_language.SyncLanguage", ""
        )
    if data.get("VocabularyFilterName") is not None:
        out["vocabulary_filter_name"] = data["VocabularyFilterName"]
    if data.get("Words") is not None:
        import capo_transcribe.types.words

        out["words"] = capo_transcribe.types.words.deserialize_cbor(data["Words"])
    return out

"""Generated from Smithy shape ``com.amazonaws.transcribe#VocabularySettingsEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.sync_language
    import capo_transcribe.types.vocabulary_name
    import capo_transcribe.types.vocabulary_phrase_list


class VocabularySettingsEntry(TypedDict, closed=True):
    language: "capo_transcribe.types.sync_language.SyncLanguage"
    """<p>The language this custom vocabulary applies to, as a base language code (for example, <code>en</code>). Each language can appear in only one entry.</p>"""
    vocabulary_name: NotRequired["capo_transcribe.types.vocabulary_name.VocabularyName"]
    """<p>The name of a custom vocabulary you created. The vocabulary must be in the <code>READY</code> state, and its language must match this entry's <code>Language</code>.</p> <p>Vocabulary names are case sensitive.</p> <p>Include either <code>VocabularyName</code> or <code>Phrases</code> in each entry, but not both.</p>"""
    phrases: NotRequired[
        "capo_transcribe.types.vocabulary_phrase_list.VocabularyPhraseList"
    ]
    """<p>Up to 100 phrases to use as a custom vocabulary, provided inline. You don't need to create the vocabulary first.</p> <p>Include either <code>Phrases</code> or <code>VocabularyName</code> in each entry, but not both.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: VocabularySettingsEntry) -> dict:
    out: dict = {}
    import capo_transcribe.types.sync_language

    out["Language"] = capo_transcribe.types.sync_language.serialize_aws_json_1_1(
        value["language"]
    )
    if "vocabulary_name" in value:
        out["VocabularyName"] = value["vocabulary_name"]
    if "phrases" in value:
        import capo_transcribe.types.vocabulary_phrase_list

        out["Phrases"] = (
            capo_transcribe.types.vocabulary_phrase_list.serialize_aws_json_1_1(
                value["phrases"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> VocabularySettingsEntry:
    out: VocabularySettingsEntry = {}  # type: ignore[typeddict-item]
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
    if data.get("VocabularyName") is not None:
        out["vocabulary_name"] = data["VocabularyName"]
    if data.get("Phrases") is not None:
        import capo_transcribe.types.vocabulary_phrase_list

        out["phrases"] = (
            capo_transcribe.types.vocabulary_phrase_list.deserialize_aws_json_1_1(
                data["Phrases"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: VocabularySettingsEntry) -> dict:
    out: dict = {}
    import capo_transcribe.types.sync_language

    out["Language"] = capo_transcribe.types.sync_language.serialize_cbor(
        value["language"]
    )
    if "vocabulary_name" in value:
        out["VocabularyName"] = value["vocabulary_name"]
    if "phrases" in value:
        import capo_transcribe.types.vocabulary_phrase_list

        out["Phrases"] = capo_transcribe.types.vocabulary_phrase_list.serialize_cbor(
            value["phrases"]
        )
    return out


def deserialize_cbor(data: dict) -> VocabularySettingsEntry:
    out: VocabularySettingsEntry = {}  # type: ignore[typeddict-item]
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
    if data.get("VocabularyName") is not None:
        out["vocabulary_name"] = data["VocabularyName"]
    if data.get("Phrases") is not None:
        import capo_transcribe.types.vocabulary_phrase_list

        out["phrases"] = capo_transcribe.types.vocabulary_phrase_list.deserialize_cbor(
            data["Phrases"]
        )
    return out

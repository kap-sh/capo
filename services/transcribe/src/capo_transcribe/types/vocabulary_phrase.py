"""Generated from Smithy shape ``com.amazonaws.transcribe#VocabularyPhrase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.vocabulary_text


class VocabularyPhrase(TypedDict, closed=True):
    text: "capo_transcribe.types.vocabulary_text.VocabularyText"
    """<p>The phrase to recognize in your audio.</p>"""
    display_as: NotRequired["capo_transcribe.types.vocabulary_text.VocabularyText"]
    """<p>How the phrase is written in your transcript. If you don't include <code>DisplayAs</code>, the phrase is written as it appears in <code>Text</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: VocabularyPhrase) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    if "display_as" in value:
        out["DisplayAs"] = value["display_as"]
    return out


def deserialize_aws_json_1_1(data: dict) -> VocabularyPhrase:
    out: VocabularyPhrase = {}  # type: ignore[typeddict-item]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    else:
        out["text"] = ""
    if data.get("DisplayAs") is not None:
        out["display_as"] = data["DisplayAs"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: VocabularyPhrase) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    if "display_as" in value:
        out["DisplayAs"] = value["display_as"]
    return out


def deserialize_cbor(data: dict) -> VocabularyPhrase:
    out: VocabularyPhrase = {}  # type: ignore[typeddict-item]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    else:
        out["text"] = ""
    if data.get("DisplayAs") is not None:
        out["display_as"] = data["DisplayAs"]
    return out

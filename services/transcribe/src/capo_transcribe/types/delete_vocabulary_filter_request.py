"""Generated from Smithy shape ``com.amazonaws.transcribe#DeleteVocabularyFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.vocabulary_filter_name


class DeleteVocabularyFilterRequest(TypedDict, closed=True):
    vocabulary_filter_name: (
        "capo_transcribe.types.vocabulary_filter_name.VocabularyFilterName"
    )
    """<p>The name of the custom vocabulary filter you want to delete. Custom vocabulary filter names are case sensitive.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteVocabularyFilterRequest) -> dict:
    out: dict = {}
    out["VocabularyFilterName"] = value["vocabulary_filter_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteVocabularyFilterRequest) -> dict:
    out: dict = {}
    out["VocabularyFilterName"] = value["vocabulary_filter_name"]
    return out

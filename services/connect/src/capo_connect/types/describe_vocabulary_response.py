"""Generated from Smithy shape ``com.amazonaws.connect#DescribeVocabularyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.vocabulary


class DescribeVocabularyResponse(TypedDict, closed=True):
    vocabulary: "capo_connect.types.vocabulary.Vocabulary"
    """<p>A list of specific words that you want Contact Lens for Connect Customer to recognize in your audio input. They are generally domain-specific words and phrases, words that Contact Lens is not recognizing, or proper nouns.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeVocabularyResponse:
    out: DescribeVocabularyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Vocabulary") is not None:
        import capo_connect.types.vocabulary

        out["vocabulary"] = capo_connect.types.vocabulary._deserialize_json(
            data["Vocabulary"]
        )
    else:
        raise DeserializationError("DescribeVocabularyResponse.vocabulary required")
    return out

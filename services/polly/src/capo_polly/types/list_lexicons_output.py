"""Generated from Smithy shape ``com.amazonaws.polly#ListLexiconsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.lexicon_description_list
    import capo_polly.types.next_token


class ListLexiconsOutput(TypedDict, closed=True):
    lexicons: NotRequired[
        "capo_polly.types.lexicon_description_list.LexiconDescriptionList"
    ]
    """<p>A list of lexicon names and attributes.</p>"""
    next_token: NotRequired["capo_polly.types.next_token.NextToken"]
    """<p>The pagination token to use in the next request to continue the listing of lexicons. <code>NextToken</code> is returned only if the response is truncated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLexiconsOutput:
    out: ListLexiconsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Lexicons") is not None:
        import capo_polly.types.lexicon_description_list

        out["lexicons"] = capo_polly.types.lexicon_description_list._deserialize_json(
            data["Lexicons"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

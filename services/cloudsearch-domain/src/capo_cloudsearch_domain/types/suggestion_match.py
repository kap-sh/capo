"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#SuggestionMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.long
    import capo_cloudsearch_domain.types.string


class SuggestionMatch(TypedDict, closed=True):
    suggestion: NotRequired["capo_cloudsearch_domain.types.string.String"]
    """<p>The string that matches the query string specified in the <code>SuggestRequest</code>. </p>"""
    score: "capo_cloudsearch_domain.types.long.Long"
    """<p>The relevance score of a suggested match.</p>"""
    id: NotRequired["capo_cloudsearch_domain.types.string.String"]
    """<p>The document ID of the suggested document.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuggestionMatch:
    out: SuggestionMatch = {}  # type: ignore[typeddict-item]
    if data.get("suggestion") is not None:
        out["suggestion"] = data["suggestion"]
    if data.get("score") is not None:
        out["score"] = data["score"]
    else:
        out["score"] = 0
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out

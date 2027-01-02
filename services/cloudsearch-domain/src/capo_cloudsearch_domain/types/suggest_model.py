"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#SuggestModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.long
    import capo_cloudsearch_domain.types.string
    import capo_cloudsearch_domain.types.suggestions


class SuggestModel(TypedDict, closed=True):
    query: NotRequired["capo_cloudsearch_domain.types.string.String"]
    """<p>The query string specified in the suggest request.</p>"""
    found: "capo_cloudsearch_domain.types.long.Long"
    """<p>The number of documents that were found to match the query string.</p>"""
    suggestions: NotRequired["capo_cloudsearch_domain.types.suggestions.Suggestions"]
    """<p>The documents that match the query string.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuggestModel:
    out: SuggestModel = {}  # type: ignore[typeddict-item]
    if data.get("query") is not None:
        out["query"] = data["query"]
    if data.get("found") is not None:
        out["found"] = data["found"]
    else:
        out["found"] = 0
    if data.get("suggestions") is not None:
        import capo_cloudsearch_domain.types.suggestions

        out["suggestions"] = (
            capo_cloudsearch_domain.types.suggestions._deserialize_json(
                data["suggestions"]
            )
        )
    return out

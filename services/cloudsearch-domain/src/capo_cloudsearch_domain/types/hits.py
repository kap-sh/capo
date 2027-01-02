"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#Hits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.hit_list
    import capo_cloudsearch_domain.types.long
    import capo_cloudsearch_domain.types.string


class Hits(TypedDict, closed=True):
    found: "capo_cloudsearch_domain.types.long.Long"
    """<p>The total number of documents that match the search request.</p>"""
    start: "capo_cloudsearch_domain.types.long.Long"
    """<p>The index of the first matching document.</p>"""
    cursor: NotRequired["capo_cloudsearch_domain.types.string.String"]
    """<p>A cursor that can be used to retrieve the next set of matching documents when you want to page through a large result set.</p>"""
    hit: NotRequired["capo_cloudsearch_domain.types.hit_list.HitList"]
    """<p>A document that matches the search request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Hits:
    out: Hits = {}  # type: ignore[typeddict-item]
    if data.get("found") is not None:
        out["found"] = data["found"]
    else:
        out["found"] = 0
    if data.get("start") is not None:
        out["start"] = data["start"]
    else:
        out["start"] = 0
    if data.get("cursor") is not None:
        out["cursor"] = data["cursor"]
    if data.get("hit") is not None:
        import capo_cloudsearch_domain.types.hit_list

        out["hit"] = capo_cloudsearch_domain.types.hit_list._deserialize_json(
            data["hit"]
        )
    return out

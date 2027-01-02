"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#Bucket``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.long
    import capo_cloudsearch_domain.types.string


class Bucket(TypedDict, closed=True):
    value: NotRequired["capo_cloudsearch_domain.types.string.String"]
    """<p>The facet value being counted.</p>"""
    count: "capo_cloudsearch_domain.types.long.Long"
    """<p>The number of hits that contain the facet value in the specified facet field.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Bucket:
    out: Bucket = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    else:
        out["count"] = 0
    return out

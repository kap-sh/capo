"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#SuggestStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.long
    import capo_cloudsearch_domain.types.string


class SuggestStatus(TypedDict, closed=True):
    timems: "capo_cloudsearch_domain.types.long.Long"
    """<p>How long it took to process the request, in milliseconds.</p>"""
    rid: NotRequired["capo_cloudsearch_domain.types.string.String"]
    """<p>The encrypted resource ID for the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuggestStatus:
    out: SuggestStatus = {}  # type: ignore[typeddict-item]
    if data.get("timems") is not None:
        out["timems"] = data["timems"]
    else:
        out["timems"] = 0
    if data.get("rid") is not None:
        out["rid"] = data["rid"]
    return out

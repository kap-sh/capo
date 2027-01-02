"""Generated from Smithy shape ``com.amazonaws.ivs#ListPlaybackKeyPairsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.max_playback_key_pair_results
    import capo_ivs.types.pagination_token


class ListPlaybackKeyPairsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_ivs.types.pagination_token.PaginationToken"]
    """<p>The first key pair to retrieve. This is used for pagination; see the <code>nextToken</code> response field.</p>"""
    max_results: NotRequired[
        "capo_ivs.types.max_playback_key_pair_results.MaxPlaybackKeyPairResults"
    ]
    """<p>Maximum number of key pairs to return. Default: your service quota or 100, whichever is smaller.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListPlaybackKeyPairsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out

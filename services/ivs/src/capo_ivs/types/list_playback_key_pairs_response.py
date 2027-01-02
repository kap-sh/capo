"""Generated from Smithy shape ``com.amazonaws.ivs#ListPlaybackKeyPairsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.pagination_token
    import capo_ivs.types.playback_key_pair_list


class ListPlaybackKeyPairsResponse(TypedDict, closed=True):
    key_pairs: "capo_ivs.types.playback_key_pair_list.PlaybackKeyPairList"
    """<p>List of key pairs.</p>"""
    next_token: NotRequired["capo_ivs.types.pagination_token.PaginationToken"]
    """<p>If there are more key pairs than <code>maxResults</code>, use <code>nextToken</code> in the request to get the next set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPlaybackKeyPairsResponse:
    out: ListPlaybackKeyPairsResponse = {}  # type: ignore[typeddict-item]
    if data.get("keyPairs") is not None:
        import capo_ivs.types.playback_key_pair_list

        out["key_pairs"] = capo_ivs.types.playback_key_pair_list._deserialize_json(
            data["keyPairs"]
        )
    else:
        out["key_pairs"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

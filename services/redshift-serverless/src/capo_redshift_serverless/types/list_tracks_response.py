"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListTracksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.pagination_token
    import capo_redshift_serverless.types.track_list


class ListTracksResponse(TypedDict, closed=True):
    tracks: NotRequired["capo_redshift_serverless.types.track_list.TrackList"]
    """<p>The returned tracks.</p>"""
    next_token: NotRequired[
        "capo_redshift_serverless.types.pagination_token.PaginationToken"
    ]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTracksResponse:
    out: ListTracksResponse = {}  # type: ignore[typeddict-item]
    if data.get("tracks") is not None:
        import capo_redshift_serverless.types.track_list

        out["tracks"] = (
            capo_redshift_serverless.types.track_list._deserialize_aws_json_1_1(
                data["tracks"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

"""Generated from Smithy shape ``com.amazonaws.s3outposts#ListEndpointsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3outposts.types.endpoints
    import capo_s3outposts.types.next_token


class ListEndpointsResult(TypedDict, closed=True):
    endpoints: NotRequired["capo_s3outposts.types.endpoints.Endpoints"]
    """<p>The list of endpoints associated with the specified Outpost.</p>"""
    next_token: NotRequired["capo_s3outposts.types.next_token.NextToken"]
    """<p>If the number of endpoints associated with the specified Outpost exceeds <code>MaxResults</code>, you can include this value in subsequent calls to this operation to retrieve more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEndpointsResult:
    out: ListEndpointsResult = {}  # type: ignore[typeddict-item]
    if data.get("Endpoints") is not None:
        import capo_s3outposts.types.endpoints

        out["endpoints"] = capo_s3outposts.types.endpoints._deserialize_json(
            data["Endpoints"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

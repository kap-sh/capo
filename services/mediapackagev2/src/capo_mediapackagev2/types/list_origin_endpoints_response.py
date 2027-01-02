"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ListOriginEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.origin_endpoints_list


class ListOriginEndpointsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mediapackagev2.types.origin_endpoints_list.OriginEndpointsList"
    ]
    """<p>The objects being returned.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token from the GET list request. Use the token to fetch the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOriginEndpointsResponse:
    out: ListOriginEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_mediapackagev2.types.origin_endpoints_list

        out["items"] = (
            capo_mediapackagev2.types.origin_endpoints_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

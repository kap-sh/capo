"""Generated from Smithy shape ``com.amazonaws.sesv2#ListMultiRegionEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.multi_region_endpoints
    import capo_sesv2.types.next_token_v2


class ListMultiRegionEndpointsResponse(TypedDict, closed=True):
    multi_region_endpoints: NotRequired[
        "capo_sesv2.types.multi_region_endpoints.MultiRegionEndpoints"
    ]
    """<p>An array that contains key multi-region endpoint (global-endpoint) properties.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token_v2.NextTokenV2"]
    """<p>A token indicating that there are additional multi-region endpoints (global-endpoints) available to be listed. Pass this token to a subsequent <code>ListMultiRegionEndpoints</code> call to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMultiRegionEndpointsResponse:
    out: ListMultiRegionEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MultiRegionEndpoints") is not None:
        import capo_sesv2.types.multi_region_endpoints

        out["multi_region_endpoints"] = (
            capo_sesv2.types.multi_region_endpoints._deserialize_json(
                data["MultiRegionEndpoints"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

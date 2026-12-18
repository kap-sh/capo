"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#ListCoreNetworkEndpointsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.filters


class ListCoreNetworkEndpointsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to retrieve in a single call.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token used for large sets of results that can't be returned in a single response.</p>"""
    filters: NotRequired["capo_route53globalresolver.types.filters.Filters"]
    """<p>Values to filter the results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCoreNetworkEndpointsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListCoreNetworkEndpointsInput:
    out: ListCoreNetworkEndpointsInput = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("filters") is not None:
        import capo_route53globalresolver.types.filters

        out["filters"] = capo_route53globalresolver.types.filters.deserialize_json(
            data["filters"]
        )
    return out

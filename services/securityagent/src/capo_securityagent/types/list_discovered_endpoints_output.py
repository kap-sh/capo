"""Generated from Smithy shape ``com.amazonaws.securityagent#ListDiscoveredEndpointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.discovered_endpoint_list
    import capo_securityagent.types.next_token


class ListDiscoveredEndpointsOutput(TypedDict, closed=True):
    discovered_endpoints: NotRequired[
        "capo_securityagent.types.discovered_endpoint_list.DiscoveredEndpointList"
    ]
    """<p>The list of discovered endpoints.</p>"""
    next_token: NotRequired["capo_securityagent.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDiscoveredEndpointsOutput:
    out: ListDiscoveredEndpointsOutput = {}  # type: ignore[typeddict-item]
    if data.get("discoveredEndpoints") is not None:
        import capo_securityagent.types.discovered_endpoint_list

        out["discovered_endpoints"] = (
            capo_securityagent.types.discovered_endpoint_list._deserialize_json(
                data["discoveredEndpoints"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

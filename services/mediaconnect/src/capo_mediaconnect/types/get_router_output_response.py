"""Generated from Smithy shape ``com.amazonaws.mediaconnect#GetRouterOutputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output


class GetRouterOutputResponse(TypedDict, closed=True):
    router_output: "capo_mediaconnect.types.router_output.RouterOutput"
    """<p>The details of the requested router output, including its configuration, state, and other attributes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRouterOutputResponse:
    out: GetRouterOutputResponse = {}  # type: ignore[typeddict-item]
    if data.get("routerOutput") is not None:
        import capo_mediaconnect.types.router_output

        out["router_output"] = capo_mediaconnect.types.router_output._deserialize_json(
            data["routerOutput"]
        )
    else:
        raise DeserializationError("GetRouterOutputResponse.router_output required")
    return out

"""Generated from Smithy shape ``com.amazonaws.mediaconnect#GetRouterInputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_input


class GetRouterInputResponse(TypedDict, closed=True):
    router_input: "capo_mediaconnect.types.router_input.RouterInput"
    """<p>The details of the requested router input, including its configuration, state, and other attributes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRouterInputResponse:
    out: GetRouterInputResponse = {}  # type: ignore[typeddict-item]
    if data.get("routerInput") is not None:
        import capo_mediaconnect.types.router_input

        out["router_input"] = capo_mediaconnect.types.router_input._deserialize_json(
            data["routerInput"]
        )
    else:
        raise DeserializationError("GetRouterInputResponse.router_input required")
    return out

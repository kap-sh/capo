"""Generated from Smithy shape ``com.amazonaws.mediaconnect#CreateRouterInputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_input


class CreateRouterInputResponse(TypedDict, closed=True):
    router_input: "capo_mediaconnect.types.router_input.RouterInput"
    """<p>The newly-created router input.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRouterInputResponse:
    out: CreateRouterInputResponse = {}  # type: ignore[typeddict-item]
    if data.get("routerInput") is not None:
        import capo_mediaconnect.types.router_input

        out["router_input"] = capo_mediaconnect.types.router_input._deserialize_json(
            data["routerInput"]
        )
    else:
        raise DeserializationError("CreateRouterInputResponse.router_input required")
    return out

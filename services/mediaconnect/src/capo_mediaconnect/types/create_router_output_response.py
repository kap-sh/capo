"""Generated from Smithy shape ``com.amazonaws.mediaconnect#CreateRouterOutputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output


class CreateRouterOutputResponse(TypedDict, closed=True):
    router_output: "capo_mediaconnect.types.router_output.RouterOutput"
    """<p>The newly-created router output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRouterOutputResponse:
    out: CreateRouterOutputResponse = {}  # type: ignore[typeddict-item]
    if data.get("routerOutput") is not None:
        import capo_mediaconnect.types.router_output

        out["router_output"] = capo_mediaconnect.types.router_output._deserialize_json(
            data["routerOutput"]
        )
    else:
        raise DeserializationError("CreateRouterOutputResponse.router_output required")
    return out

"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedGateway``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.gateway_state


class ListedGateway(TypedDict, closed=True):
    gateway_arn: NotRequired["str"]
    """<p> The Amazon Resource Name (ARN) of the gateway.</p>"""
    gateway_state: NotRequired["capo_mediaconnect.types.gateway_state.GatewayState"]
    """<p> The status of the gateway.</p>"""
    name: NotRequired["str"]
    """<p> The name of the gateway.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListedGateway:
    out: ListedGateway = {}  # type: ignore[typeddict-item]
    if data.get("gatewayArn") is not None:
        out["gateway_arn"] = data["gatewayArn"]
    if data.get("gatewayState") is not None:
        import capo_mediaconnect.types.gateway_state

        out["gateway_state"] = capo_mediaconnect.types.gateway_state._deserialize_json(
            data["gatewayState"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out

"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DeregisterGatewayInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.instance_state


class DeregisterGatewayInstanceResponse(TypedDict, closed=True):
    gateway_instance_arn: NotRequired["str"]
    """<p> The ARN of the instance.</p>"""
    instance_state: NotRequired["capo_mediaconnect.types.instance_state.InstanceState"]
    """<p> The status of the instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeregisterGatewayInstanceResponse:
    out: DeregisterGatewayInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("gatewayInstanceArn") is not None:
        out["gateway_instance_arn"] = data["gatewayInstanceArn"]
    if data.get("instanceState") is not None:
        import capo_mediaconnect.types.instance_state

        out["instance_state"] = (
            capo_mediaconnect.types.instance_state._deserialize_json(
                data["instanceState"]
            )
        )
    return out

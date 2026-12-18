"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DeregisterGatewayInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.gateway_instance_arn


class DeregisterGatewayInstanceRequest(TypedDict, closed=True):
    force: NotRequired["bool"]
    """<p> Force the deregistration of an instance. Force will deregister an instance, even if there are bridges running on it.</p>"""
    gateway_instance_arn: (
        "capo_mediaconnect.types.gateway_instance_arn.GatewayInstanceArn"
    )
    """<p> The Amazon Resource Name (ARN) of the gateway that contains the instance that you want to deregister.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeregisterGatewayInstanceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeregisterGatewayInstanceRequest:
    out: DeregisterGatewayInstanceRequest = {}  # type: ignore[typeddict-item]
    if data.get("Force") is not None:
        out["force"] = data["Force"]
    if data.get("GatewayInstanceArn") is not None:
        out["gateway_instance_arn"] = data["GatewayInstanceArn"]
    else:
        out["gateway_instance_arn"] = ""
    return out

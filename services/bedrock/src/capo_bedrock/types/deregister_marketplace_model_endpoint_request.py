"""Generated from Smithy shape ``com.amazonaws.bedrock#DeregisterMarketplaceModelEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.arn


class DeregisterMarketplaceModelEndpointRequest(TypedDict, closed=True):
    endpoint_arn: "capo_bedrock.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the endpoint you want to deregister.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeregisterMarketplaceModelEndpointRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeregisterMarketplaceModelEndpointRequest:
    out: DeregisterMarketplaceModelEndpointRequest = {}  # type: ignore[typeddict-item]
    if data.get("endpointArn") is not None:
        out["endpoint_arn"] = data["endpointArn"]
    else:
        out["endpoint_arn"] = ""
    return out

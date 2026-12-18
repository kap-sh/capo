"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#DeleteGatewayRateLimitRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.gateway_identifier
    import capo_bedrock_agentcore_control.types.gateway_rate_limit_id


class DeleteGatewayRateLimitRequest(TypedDict, closed=True):
    gateway_identifier: (
        "capo_bedrock_agentcore_control.types.gateway_identifier.GatewayIdentifier"
    )
    """<p>The unique identifier of the gateway.</p>"""
    rate_limit_id: (
        "capo_bedrock_agentcore_control.types.gateway_rate_limit_id.GatewayRateLimitId"
    )
    """<p>The unique identifier of the rate limit to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteGatewayRateLimitRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteGatewayRateLimitRequest:
    out: DeleteGatewayRateLimitRequest = {}  # type: ignore[typeddict-item]
    if data.get("gatewayIdentifier") is not None:
        out["gateway_identifier"] = data["gatewayIdentifier"]
    else:
        out["gateway_identifier"] = ""
    if data.get("rateLimitId") is not None:
        out["rate_limit_id"] = data["rateLimitId"]
    else:
        out["rate_limit_id"] = ""
    return out

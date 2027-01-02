"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GetGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.gateway_identifier


class GetGatewayRequest(TypedDict, closed=True):
    gateway_identifier: (
        "capo_bedrock_agentcore_control.types.gateway_identifier.GatewayIdentifier"
    )
    """<p>The identifier of the gateway to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetGatewayRequest) -> dict:
    out: dict = {}
    return out

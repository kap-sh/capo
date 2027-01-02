"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AgentCoreGatewayProtocolType``."""

from typing import Literal, TypeAlias, cast

AgentCoreGatewayProtocolType: TypeAlias = Literal["MCP",]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentCoreGatewayProtocolType) -> str:
    return value


def _deserialize_json(data: str) -> AgentCoreGatewayProtocolType:
    return cast(AgentCoreGatewayProtocolType, data)

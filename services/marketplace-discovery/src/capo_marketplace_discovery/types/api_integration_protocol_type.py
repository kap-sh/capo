"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiIntegrationProtocolType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of integration protocol.</p> <dl> <dt>A2A</dt> <dd> <p>Agent-to-Agent protocol.</p> </dd> <dt>MCP</dt> <dd> <p>Model Context Protocol.</p> </dd> </dl>"""
ApiIntegrationProtocolType: TypeAlias = Literal[
    "A2A",
    "MCP",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiIntegrationProtocolType) -> str:
    return value


def deserialize_json(data: str) -> ApiIntegrationProtocolType:
    return cast(ApiIntegrationProtocolType, data)

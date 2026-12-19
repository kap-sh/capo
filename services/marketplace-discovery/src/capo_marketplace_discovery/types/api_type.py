"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of an API fulfillment option.</p> <dl> <dt>AGENT</dt> <dd> <p>An API-based agent.</p> </dd> <dt>GUARDRAIL</dt> <dd> <p>An API-based guardrail.</p> </dd> <dt>KNOWLEDGE_BASE</dt> <dd> <p>An API-based knowledge base.</p> </dd> <dt>MCP_SERVER</dt> <dd> <p>An API-based Model Context Protocol (MCP) server.</p> </dd> <dt>OTHER</dt> <dd> <p>An API type that is not one of the defined values.</p> </dd> </dl>"""
ApiType: TypeAlias = Literal[
    "AGENT",
    "GUARDRAIL",
    "KNOWLEDGE_BASE",
    "MCP_SERVER",
    "OTHER",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiType) -> str:
    return value


def deserialize_json(data: str) -> ApiType:
    return cast(ApiType, data)

"""Generated from Smithy shape ``com.amazonaws.apiportal#Workload``."""

from typing import Literal, TypeAlias, cast

"""An AI protocol seen in an API's traffic, detected by the front door from request or response headers (and, for A2A, a query parameter). MCP - Model Context Protocol. LLM - traffic to or from an LLM inference server or gateway. A2A - Agent2Agent protocol."""
Workload: TypeAlias = Literal[
    "MCP",
    "LLM",
    "A2A",
]


# --- restJson1 ser/de ---
def serialize_json(value: Workload) -> str:
    return value


def deserialize_json(data: str) -> Workload:
    return cast(Workload, data)

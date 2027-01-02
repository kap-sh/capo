"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryFeature``."""

from typing import Literal, TypeAlias, cast

"""An optional discovery capability, enabled per discovery configuration. AI_DISCOVERY - also identify AI protocols (MCP, LLM, A2A) in each API's traffic and report them as the API's workloads."""
DiscoveryFeature: TypeAlias = Literal["AI_DISCOVERY",]


# --- restJson1 ser/de ---
def _serialize_json(value: DiscoveryFeature) -> str:
    return value


def _deserialize_json(data: str) -> DiscoveryFeature:
    return cast(DiscoveryFeature, data)

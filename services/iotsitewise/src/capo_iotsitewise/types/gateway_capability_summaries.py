"""Generated from Smithy shape ``com.amazonaws.iotsitewise#GatewayCapabilitySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.gateway_capability_summary

GatewayCapabilitySummaries: TypeAlias = list[
    "capo_iotsitewise.types.gateway_capability_summary.GatewayCapabilitySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GatewayCapabilitySummaries:
    import capo_iotsitewise.types.gateway_capability_summary

    out: GatewayCapabilitySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.gateway_capability_summary._deserialize_json(item)
        )
    return out

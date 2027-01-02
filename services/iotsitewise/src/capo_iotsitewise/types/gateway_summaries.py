"""Generated from Smithy shape ``com.amazonaws.iotsitewise#GatewaySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.gateway_summary

GatewaySummaries: TypeAlias = list[
    "capo_iotsitewise.types.gateway_summary.GatewaySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GatewaySummaries:
    import capo_iotsitewise.types.gateway_summary

    out: GatewaySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.gateway_summary._deserialize_json(item))
    return out

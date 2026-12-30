"""Generated from Smithy shape ``com.amazonaws.iotsitewise#InterfaceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.interface_summary

InterfaceSummaries: TypeAlias = list[
    "capo_iotsitewise.types.interface_summary.InterfaceSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> InterfaceSummaries:
    import capo_iotsitewise.types.interface_summary

    out: InterfaceSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.interface_summary.deserialize_json(item))
    return out

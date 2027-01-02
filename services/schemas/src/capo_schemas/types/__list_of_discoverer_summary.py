"""Generated from Smithy shape ``com.amazonaws.schemas#__listOfDiscovererSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_schemas.types.discoverer_summary

__listOfDiscovererSummary: TypeAlias = list[
    "capo_schemas.types.discoverer_summary.DiscovererSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfDiscovererSummary:
    import capo_schemas.types.discoverer_summary

    out: __listOfDiscovererSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_schemas.types.discoverer_summary._deserialize_json(item))
    return out

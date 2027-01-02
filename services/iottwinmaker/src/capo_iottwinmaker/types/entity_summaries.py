"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#EntitySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.entity_summary

EntitySummaries: TypeAlias = list[
    "capo_iottwinmaker.types.entity_summary.EntitySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EntitySummaries:
    import capo_iottwinmaker.types.entity_summary

    out: EntitySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.entity_summary._deserialize_json(item))
    return out

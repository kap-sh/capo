"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetRelationshipSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_relationship_summary

AssetRelationshipSummaries: TypeAlias = list[
    "capo_iotsitewise.types.asset_relationship_summary.AssetRelationshipSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AssetRelationshipSummaries:
    import capo_iotsitewise.types.asset_relationship_summary

    out: AssetRelationshipSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.asset_relationship_summary.deserialize_json(item)
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_summary

AssetSummaries: TypeAlias = list["capo_iotsitewise.types.asset_summary.AssetSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AssetSummaries:
    import capo_iotsitewise.types.asset_summary

    out: AssetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_summary.deserialize_json(item))
    return out

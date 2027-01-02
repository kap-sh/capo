"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_summary

AssetModelSummaries: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_summary.AssetModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetModelSummaries:
    import capo_iotsitewise.types.asset_model_summary

    out: AssetModelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_model_summary._deserialize_json(item))
    return out

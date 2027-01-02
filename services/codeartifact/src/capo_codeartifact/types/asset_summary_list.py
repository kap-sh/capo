"""Generated from Smithy shape ``com.amazonaws.codeartifact#AssetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.asset_summary

AssetSummaryList: TypeAlias = list["capo_codeartifact.types.asset_summary.AssetSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetSummaryList:
    import capo_codeartifact.types.asset_summary

    out: AssetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeartifact.types.asset_summary._deserialize_json(item))
    return out

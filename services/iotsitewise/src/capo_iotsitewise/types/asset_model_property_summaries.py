"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelPropertySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_property_summary

AssetModelPropertySummaries: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_property_summary.AssetModelPropertySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetModelPropertySummaries:
    import capo_iotsitewise.types.asset_model_property_summary

    out: AssetModelPropertySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.asset_model_property_summary._deserialize_json(item)
        )
    return out

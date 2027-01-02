"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetPropertySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_property_summary

AssetPropertySummaries: TypeAlias = list[
    "capo_iotsitewise.types.asset_property_summary.AssetPropertySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetPropertySummaries:
    import capo_iotsitewise.types.asset_property_summary

    out: AssetPropertySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.asset_property_summary._deserialize_json(item)
        )
    return out

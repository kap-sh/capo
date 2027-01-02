"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssociatedAssetsSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.associated_assets_summary

AssociatedAssetsSummaries: TypeAlias = list[
    "capo_iotsitewise.types.associated_assets_summary.AssociatedAssetsSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociatedAssetsSummaries:
    import capo_iotsitewise.types.associated_assets_summary

    out: AssociatedAssetsSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.associated_assets_summary._deserialize_json(item)
        )
    return out

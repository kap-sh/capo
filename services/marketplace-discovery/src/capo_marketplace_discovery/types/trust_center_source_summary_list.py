"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterSourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.trust_center_source_summary

TrustCenterSourceSummaryList: TypeAlias = list[
    "capo_marketplace_discovery.types.trust_center_source_summary.TrustCenterSourceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrustCenterSourceSummaryList:
    import capo_marketplace_discovery.types.trust_center_source_summary

    out: TrustCenterSourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.trust_center_source_summary._deserialize_json(
                item
            )
        )
    return out

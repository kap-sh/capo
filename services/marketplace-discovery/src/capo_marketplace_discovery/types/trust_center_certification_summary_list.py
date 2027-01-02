"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterCertificationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.trust_center_certification_summary

TrustCenterCertificationSummaryList: TypeAlias = list[
    "capo_marketplace_discovery.types.trust_center_certification_summary.TrustCenterCertificationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrustCenterCertificationSummaryList:
    import capo_marketplace_discovery.types.trust_center_certification_summary

    out: TrustCenterCertificationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.trust_center_certification_summary._deserialize_json(
                item
            )
        )
    return out

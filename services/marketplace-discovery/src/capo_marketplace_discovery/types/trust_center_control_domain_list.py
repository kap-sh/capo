"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterControlDomainList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.trust_center_control_domain

TrustCenterControlDomainList: TypeAlias = list[
    "capo_marketplace_discovery.types.trust_center_control_domain.TrustCenterControlDomain"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrustCenterControlDomainList:
    import capo_marketplace_discovery.types.trust_center_control_domain

    out: TrustCenterControlDomainList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.trust_center_control_domain._deserialize_json(
                item
            )
        )
    return out

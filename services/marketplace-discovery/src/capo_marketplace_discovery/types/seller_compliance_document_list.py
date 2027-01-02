"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SellerComplianceDocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.seller_compliance_document

SellerComplianceDocumentList: TypeAlias = list[
    "capo_marketplace_discovery.types.seller_compliance_document.SellerComplianceDocument"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SellerComplianceDocumentList:
    import capo_marketplace_discovery.types.seller_compliance_document

    out: SellerComplianceDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_discovery.types.seller_compliance_document._deserialize_json(
                item
            )
        )
    return out

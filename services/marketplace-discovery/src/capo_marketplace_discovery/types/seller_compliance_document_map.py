"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SellerComplianceDocumentMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.country_code
    import capo_marketplace_discovery.types.seller_compliance_document_list

SellerComplianceDocumentMap: TypeAlias = dict[
    "capo_marketplace_discovery.types.country_code.CountryCode",
    "capo_marketplace_discovery.types.seller_compliance_document_list.SellerComplianceDocumentList",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: SellerComplianceDocumentMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_marketplace_discovery.types.seller_compliance_document_list

        out[key] = (
            capo_marketplace_discovery.types.seller_compliance_document_list.serialize_json(
                value
            )
        )
    return out


def deserialize_json(data: dict) -> SellerComplianceDocumentMap:
    out: SellerComplianceDocumentMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_marketplace_discovery.types.seller_compliance_document_list

        out[key] = (
            capo_marketplace_discovery.types.seller_compliance_document_list.deserialize_json(
                value
            )
        )
    return out

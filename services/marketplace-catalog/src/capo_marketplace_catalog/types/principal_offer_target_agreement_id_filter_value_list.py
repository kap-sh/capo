"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferTargetAgreementIdFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_target_agreement_id_string

PrincipalOfferTargetAgreementIdFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.principal_offer_target_agreement_id_string.PrincipalOfferTargetAgreementIdString"
]


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferTargetAgreementIdFilterValueList) -> list:
    return list(value)


def deserialize_json(data: list) -> PrincipalOfferTargetAgreementIdFilterValueList:
    return [item for item in data if item is not None]

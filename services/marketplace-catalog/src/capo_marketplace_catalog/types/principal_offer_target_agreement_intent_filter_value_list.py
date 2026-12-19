"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferTargetAgreementIntentFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string

PrincipalOfferTargetAgreementIntentFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string.PrincipalOfferTargetAgreementIntentString"
]


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferTargetAgreementIntentFilterValueList) -> list:
    import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> PrincipalOfferTargetAgreementIntentFilterValueList:
    import capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string

    out: PrincipalOfferTargetAgreementIntentFilterValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.principal_offer_target_agreement_intent_string.deserialize_json(
                item
            )
        )
    return out

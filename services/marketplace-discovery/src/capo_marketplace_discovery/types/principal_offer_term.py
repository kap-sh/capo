"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PrincipalOfferTerm``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError
from capo_marketplace_discovery.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.discount_pricing_term
    import capo_marketplace_discovery.types.legal_term
    import capo_marketplace_discovery.types.validity_term


class PrincipalOfferTermDiscountPricingTermMember(TypedDict, closed=True):
    discountPricingTerm: (
        "capo_marketplace_discovery.types.discount_pricing_term.DiscountPricingTerm"
    )


class PrincipalOfferTermValidityTermMember(TypedDict, closed=True):
    validityTerm: "capo_marketplace_discovery.types.validity_term.ValidityTerm"


class PrincipalOfferTermLegalTermMember(TypedDict, closed=True):
    legalTerm: "capo_marketplace_discovery.types.legal_term.LegalTerm"


PrincipalOfferTerm: TypeAlias = (
    PrincipalOfferTermDiscountPricingTermMember
    | PrincipalOfferTermValidityTermMember
    | PrincipalOfferTermLegalTermMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PrincipalOfferTerm:
    if data.get("discountPricingTerm") is not None:
        import capo_marketplace_discovery.types.discount_pricing_term

        return {
            "discountPricingTerm": capo_marketplace_discovery.types.discount_pricing_term._deserialize_json(
                data["discountPricingTerm"]
            )
        }
    elif data.get("validityTerm") is not None:
        import capo_marketplace_discovery.types.validity_term

        return {
            "validityTerm": capo_marketplace_discovery.types.validity_term._deserialize_json(
                data["validityTerm"]
            )
        }
    elif data.get("legalTerm") is not None:
        import capo_marketplace_discovery.types.legal_term

        return {
            "legalTerm": capo_marketplace_discovery.types.legal_term._deserialize_json(
                data["legalTerm"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PrincipalOfferTerm: no recognized variant key")

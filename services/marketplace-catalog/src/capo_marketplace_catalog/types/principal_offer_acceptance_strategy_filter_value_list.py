"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferAcceptanceStrategyFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string

PrincipalOfferAcceptanceStrategyFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string.PrincipalOfferAcceptanceStrategyString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalOfferAcceptanceStrategyFilterValueList) -> list:
    import capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.principal_offer_acceptance_strategy_string._serialize_json(
                item
            )
        )
    return out

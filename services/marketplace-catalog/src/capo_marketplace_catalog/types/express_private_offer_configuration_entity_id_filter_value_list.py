"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ExpressPrivateOfferConfigurationEntityIdFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.express_private_offer_configuration_entity_id_string

ExpressPrivateOfferConfigurationEntityIdFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.express_private_offer_configuration_entity_id_string.ExpressPrivateOfferConfigurationEntityIdString"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: ExpressPrivateOfferConfigurationEntityIdFilterValueList,
) -> list:
    return list(value)

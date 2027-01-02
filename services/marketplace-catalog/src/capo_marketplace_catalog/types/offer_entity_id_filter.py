"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferEntityIdFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_entity_id_filter_value_list


class OfferEntityIdFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.offer_entity_id_filter_value_list.OfferEntityIdFilterValueList"
    ]
    """<p>Allows filtering on entity id of an offer with list input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OfferEntityIdFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.offer_entity_id_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.offer_entity_id_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferNameFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_name_filter_value_list
    import capo_marketplace_catalog.types.principal_offer_name_string


class PrincipalOfferNameFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_name_filter_value_list.PrincipalOfferNameFilterValueList"
    ]
    """<p>Allows filtering on the <code>Name</code> of a principal offer with list input.</p>"""
    wild_card_value: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_name_string.PrincipalOfferNameString"
    ]
    """<p>Allows filtering on the <code>Name</code> of a principal offer with wild card input.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferNameFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.principal_offer_name_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.principal_offer_name_filter_value_list.serialize_json(
                value["value_list"]
            )
        )
    if "wild_card_value" in value:
        out["WildCardValue"] = value["wild_card_value"]
    return out


def deserialize_json(data: dict) -> PrincipalOfferNameFilter:
    out: PrincipalOfferNameFilter = {}  # type: ignore[typeddict-item]
    if data.get("ValueList") is not None:
        import capo_marketplace_catalog.types.principal_offer_name_filter_value_list

        out["value_list"] = (
            capo_marketplace_catalog.types.principal_offer_name_filter_value_list.deserialize_json(
                data["ValueList"]
            )
        )
    if data.get("WildCardValue") is not None:
        out["wild_card_value"] = data["WildCardValue"]
    return out

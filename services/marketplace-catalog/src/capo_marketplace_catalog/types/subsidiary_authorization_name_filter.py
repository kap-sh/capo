"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SubsidiaryAuthorizationNameFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.subsidiary_authorization_name_filter_value_list
    import capo_marketplace_catalog.types.subsidiary_authorization_name_filter_wildcard


class SubsidiaryAuthorizationNameFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.subsidiary_authorization_name_filter_value_list.SubsidiaryAuthorizationNameFilterValueList"
    ]
    """<p>A list of names to filter by. The operation returns subsidiary authorizations with a name that matches any value in this list. You can include up to 10 names in this list.</p>"""
    wild_card_value: NotRequired[
        "capo_marketplace_catalog.types.subsidiary_authorization_name_filter_wildcard.SubsidiaryAuthorizationNameFilterWildcard"
    ]
    """<p>A partial name to filter by. The operation returns subsidiary authorizations whose name contains this value. The value must be at least 3 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubsidiaryAuthorizationNameFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.subsidiary_authorization_name_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.subsidiary_authorization_name_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    if "wild_card_value" in value:
        out["WildCardValue"] = value["wild_card_value"]
    return out

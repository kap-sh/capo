"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ContainerProductTitleFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.container_product_title_filter_value_list
    import capo_marketplace_catalog.types.container_product_title_string


class ContainerProductTitleFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.container_product_title_filter_value_list.ContainerProductTitleFilterValueList"
    ]
    """<p>A string array of unique product title values to be filtered on.</p>"""
    wild_card_value: NotRequired[
        "capo_marketplace_catalog.types.container_product_title_string.ContainerProductTitleString"
    ]
    """<p>A string that will be the <code>wildCard</code> input for product tile filter. It matches the provided value as a substring in the actual value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContainerProductTitleFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.container_product_title_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.container_product_title_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    if "wild_card_value" in value:
        out["WildCardValue"] = value["wild_card_value"]
    return out

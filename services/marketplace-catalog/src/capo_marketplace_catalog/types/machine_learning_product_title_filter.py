"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#MachineLearningProductTitleFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.machine_learning_product_title_filter_value_list
    import capo_marketplace_catalog.types.machine_learning_product_title_string


class MachineLearningProductTitleFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.machine_learning_product_title_filter_value_list.MachineLearningProductTitleFilterValueList"
    ]
    """<p>A list of product titles to filter by. The operation returns machine learning products with titles that exactly match the values in this list.</p>"""
    wild_card_value: NotRequired[
        "capo_marketplace_catalog.types.machine_learning_product_title_string.MachineLearningProductTitleString"
    ]
    """<p>A wildcard value to filter product titles. The operation returns machine learning products with titles that match this wildcard pattern.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MachineLearningProductTitleFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.machine_learning_product_title_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.machine_learning_product_title_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    if "wild_card_value" in value:
        out["WildCardValue"] = value["wild_card_value"]
    return out

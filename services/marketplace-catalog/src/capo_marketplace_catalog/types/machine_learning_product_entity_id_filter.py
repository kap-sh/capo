"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#MachineLearningProductEntityIdFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.machine_learning_product_entity_id_filter_value_list


class MachineLearningProductEntityIdFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.machine_learning_product_entity_id_filter_value_list.MachineLearningProductEntityIdFilterValueList"
    ]
    """<p>A list of entity IDs to filter by. The operation returns machine learning products with entity IDs that match the values in this list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MachineLearningProductEntityIdFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.machine_learning_product_entity_id_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.machine_learning_product_entity_id_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SaaSProductEntityIdFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.saa_s_product_entity_id_filter_value_list


class SaaSProductEntityIdFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.saa_s_product_entity_id_filter_value_list.SaaSProductEntityIdFilterValueList"
    ]
    """<p>A string array of unique entity id values to be filtered on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SaaSProductEntityIdFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.saa_s_product_entity_id_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.saa_s_product_entity_id_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out

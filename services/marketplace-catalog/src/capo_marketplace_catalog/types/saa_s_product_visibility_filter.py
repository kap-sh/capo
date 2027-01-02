"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SaaSProductVisibilityFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.saa_s_product_visibility_filter_value_list


class SaaSProductVisibilityFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.saa_s_product_visibility_filter_value_list.SaaSProductVisibilityFilterValueList"
    ]
    """<p>A string array of unique visibility values to be filtered on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SaaSProductVisibilityFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.saa_s_product_visibility_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.saa_s_product_visibility_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out

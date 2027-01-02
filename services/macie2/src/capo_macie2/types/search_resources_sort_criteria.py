"""Generated from Smithy shape ``com.amazonaws.macie2#SearchResourcesSortCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.order_by
    import capo_macie2.types.search_resources_sort_attribute_name


class SearchResourcesSortCriteria(TypedDict, closed=True):
    attribute_name: NotRequired[
        "capo_macie2.types.search_resources_sort_attribute_name.SearchResourcesSortAttributeName"
    ]
    """<p>The property to sort the results by.</p>"""
    order_by: NotRequired["capo_macie2.types.order_by.OrderBy"]
    """<p>The sort order to apply to the results, based on the value for the property specified by the attributeName property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchResourcesSortCriteria) -> dict:
    out: dict = {}
    if "attribute_name" in value:
        import capo_macie2.types.search_resources_sort_attribute_name

        out["attributeName"] = (
            capo_macie2.types.search_resources_sort_attribute_name._serialize_json(
                value["attribute_name"]
            )
        )
    if "order_by" in value:
        import capo_macie2.types.order_by

        out["orderBy"] = capo_macie2.types.order_by._serialize_json(value["order_by"])
    return out

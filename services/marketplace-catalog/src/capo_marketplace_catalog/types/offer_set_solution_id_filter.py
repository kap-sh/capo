"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSetSolutionIdFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_set_solution_id_filter_value_list


class OfferSetSolutionIdFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.offer_set_solution_id_filter_value_list.OfferSetSolutionIdFilterValueList"
    ]
    """<p>Allows filtering on the <code>SolutionId</code> of an offer set with list input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSetSolutionIdFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.offer_set_solution_id_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.offer_set_solution_id_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out

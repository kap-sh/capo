"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSetSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.date_time_iso8601
    import capo_marketplace_catalog.types.offer_set_associated_offer_ids_list
    import capo_marketplace_catalog.types.offer_set_name_string
    import capo_marketplace_catalog.types.offer_set_solution_id_string
    import capo_marketplace_catalog.types.offer_set_state_string


class OfferSetSummary(TypedDict, closed=True):
    name: NotRequired[
        "capo_marketplace_catalog.types.offer_set_name_string.OfferSetNameString"
    ]
    """<p>The name of the offer set.</p>"""
    state: NotRequired[
        "capo_marketplace_catalog.types.offer_set_state_string.OfferSetStateString"
    ]
    """<p>The state of the offer set.</p>"""
    release_date: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>The release date of the offer set.</p>"""
    associated_offer_ids: NotRequired[
        "capo_marketplace_catalog.types.offer_set_associated_offer_ids_list.OfferSetAssociatedOfferIdsList"
    ]
    """<p>The list of offer IDs associated with the offer set.</p>"""
    solution_id: NotRequired[
        "capo_marketplace_catalog.types.offer_set_solution_id_string.OfferSetSolutionIdString"
    ]
    """<p>The solution ID associated with the offer set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OfferSetSummary:
    out: OfferSetSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("State") is not None:
        import capo_marketplace_catalog.types.offer_set_state_string

        out["state"] = (
            capo_marketplace_catalog.types.offer_set_state_string._deserialize_json(
                data["State"]
            )
        )
    if data.get("ReleaseDate") is not None:
        out["release_date"] = data["ReleaseDate"]
    if data.get("AssociatedOfferIds") is not None:
        import capo_marketplace_catalog.types.offer_set_associated_offer_ids_list

        out["associated_offer_ids"] = (
            capo_marketplace_catalog.types.offer_set_associated_offer_ids_list._deserialize_json(
                data["AssociatedOfferIds"]
            )
        )
    if data.get("SolutionId") is not None:
        out["solution_id"] = data["SolutionId"]
    return out

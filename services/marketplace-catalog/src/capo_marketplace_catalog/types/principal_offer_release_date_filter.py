"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferReleaseDateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_release_date_filter_date_range


class PrincipalOfferReleaseDateFilter(TypedDict, closed=True):
    date_range: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_release_date_filter_date_range.PrincipalOfferReleaseDateFilterDateRange"
    ]
    """<p>Allows filtering on the <code>ReleaseDate</code> of a principal offer with date range as input.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferReleaseDateFilter) -> dict:
    out: dict = {}
    if "date_range" in value:
        import capo_marketplace_catalog.types.principal_offer_release_date_filter_date_range

        out["DateRange"] = (
            capo_marketplace_catalog.types.principal_offer_release_date_filter_date_range.serialize_json(
                value["date_range"]
            )
        )
    return out


def deserialize_json(data: dict) -> PrincipalOfferReleaseDateFilter:
    out: PrincipalOfferReleaseDateFilter = {}  # type: ignore[typeddict-item]
    if data.get("DateRange") is not None:
        import capo_marketplace_catalog.types.principal_offer_release_date_filter_date_range

        out["date_range"] = (
            capo_marketplace_catalog.types.principal_offer_release_date_filter_date_range.deserialize_json(
                data["DateRange"]
            )
        )
    return out

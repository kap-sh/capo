"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferLastModifiedDateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_last_modified_date_filter_date_range


class PrincipalOfferLastModifiedDateFilter(TypedDict, closed=True):
    date_range: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_last_modified_date_filter_date_range.PrincipalOfferLastModifiedDateFilterDateRange"
    ]
    """<p>Allows filtering on the <code>LastModifiedDate</code> of a principal offer with date range as input.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferLastModifiedDateFilter) -> dict:
    out: dict = {}
    if "date_range" in value:
        import capo_marketplace_catalog.types.principal_offer_last_modified_date_filter_date_range

        out["DateRange"] = (
            capo_marketplace_catalog.types.principal_offer_last_modified_date_filter_date_range.serialize_json(
                value["date_range"]
            )
        )
    return out


def deserialize_json(data: dict) -> PrincipalOfferLastModifiedDateFilter:
    out: PrincipalOfferLastModifiedDateFilter = {}  # type: ignore[typeddict-item]
    if data.get("DateRange") is not None:
        import capo_marketplace_catalog.types.principal_offer_last_modified_date_filter_date_range

        out["date_range"] = (
            capo_marketplace_catalog.types.principal_offer_last_modified_date_filter_date_range.deserialize_json(
                data["DateRange"]
            )
        )
    return out

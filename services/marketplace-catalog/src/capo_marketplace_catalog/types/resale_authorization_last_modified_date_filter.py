"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationLastModifiedDateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_last_modified_date_filter_date_range


class ResaleAuthorizationLastModifiedDateFilter(TypedDict, closed=True):
    date_range: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_last_modified_date_filter_date_range.ResaleAuthorizationLastModifiedDateFilterDateRange"
    ]
    """<p>Allows filtering on the <code>LastModifiedDate</code> of a ResaleAuthorization with date range as input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationLastModifiedDateFilter) -> dict:
    out: dict = {}
    if "date_range" in value:
        import capo_marketplace_catalog.types.resale_authorization_last_modified_date_filter_date_range

        out["DateRange"] = (
            capo_marketplace_catalog.types.resale_authorization_last_modified_date_filter_date_range._serialize_json(
                value["date_range"]
            )
        )
    return out

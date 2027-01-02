"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SubsidiaryAuthorizationLastModifiedDateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.subsidiary_authorization_last_modified_date_filter_date_range


class SubsidiaryAuthorizationLastModifiedDateFilter(TypedDict, closed=True):
    date_range: NotRequired[
        "capo_marketplace_catalog.types.subsidiary_authorization_last_modified_date_filter_date_range.SubsidiaryAuthorizationLastModifiedDateFilterDateRange"
    ]
    """<p>A date range to filter by. The operation returns subsidiary authorizations with last modified dates that fall within this range.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubsidiaryAuthorizationLastModifiedDateFilter) -> dict:
    out: dict = {}
    if "date_range" in value:
        import capo_marketplace_catalog.types.subsidiary_authorization_last_modified_date_filter_date_range

        out["DateRange"] = (
            capo_marketplace_catalog.types.subsidiary_authorization_last_modified_date_filter_date_range._serialize_json(
                value["date_range"]
            )
        )
    return out

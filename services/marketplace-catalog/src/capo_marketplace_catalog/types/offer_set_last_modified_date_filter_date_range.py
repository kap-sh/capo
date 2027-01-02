"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSetLastModifiedDateFilterDateRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.date_time_iso8601


class OfferSetLastModifiedDateFilterDateRange(TypedDict, closed=True):
    after_value: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>Allows filtering on the <code>LastModifiedDate</code> of an offer set after a date.</p>"""
    before_value: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>Allows filtering on the <code>LastModifiedDate</code> of an offer set before a date.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSetLastModifiedDateFilterDateRange) -> dict:
    out: dict = {}
    if "after_value" in value:
        out["AfterValue"] = value["after_value"]
    if "before_value" in value:
        out["BeforeValue"] = value["before_value"]
    return out

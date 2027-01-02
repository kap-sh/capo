"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationAvailabilityEndDateFilterDateRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.date_time_iso8601


class ResaleAuthorizationAvailabilityEndDateFilterDateRange(TypedDict, closed=True):
    after_value: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>Allows filtering on <code>AvailabilityEndDate</code> of a ResaleAuthorization after a date.</p>"""
    before_value: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>Allows filtering on <code>AvailabilityEndDate</code> of a ResaleAuthorization before a date.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: ResaleAuthorizationAvailabilityEndDateFilterDateRange,
) -> dict:
    out: dict = {}
    if "after_value" in value:
        out["AfterValue"] = value["after_value"]
    if "before_value" in value:
        out["BeforeValue"] = value["before_value"]
    return out

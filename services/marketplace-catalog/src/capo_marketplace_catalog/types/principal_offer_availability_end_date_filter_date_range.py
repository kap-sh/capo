"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferAvailabilityEndDateFilterDateRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.date_time_iso8601


class PrincipalOfferAvailabilityEndDateFilterDateRange(TypedDict, closed=True):
    after_value: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>Allows filtering on the <code>AvailabilityEndDate</code> of a principal offer after a date.</p>"""
    before_value: NotRequired[
        "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
    ]
    """<p>Allows filtering on the <code>AvailabilityEndDate</code> of a principal offer before a date.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferAvailabilityEndDateFilterDateRange) -> dict:
    out: dict = {}
    if "after_value" in value:
        out["AfterValue"] = value["after_value"]
    if "before_value" in value:
        out["BeforeValue"] = value["before_value"]
    return out


def deserialize_json(data: dict) -> PrincipalOfferAvailabilityEndDateFilterDateRange:
    out: PrincipalOfferAvailabilityEndDateFilterDateRange = {}  # type: ignore[typeddict-item]
    if data.get("AfterValue") is not None:
        out["after_value"] = data["AfterValue"]
    if data.get("BeforeValue") is not None:
        out["before_value"] = data["BeforeValue"]
    return out

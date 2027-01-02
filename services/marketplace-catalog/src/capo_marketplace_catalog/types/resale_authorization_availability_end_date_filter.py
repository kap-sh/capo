"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationAvailabilityEndDateFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter_date_range
    import capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter_value_list


class ResaleAuthorizationAvailabilityEndDateFilter(TypedDict, closed=True):
    date_range: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter_date_range.ResaleAuthorizationAvailabilityEndDateFilterDateRange"
    ]
    """<p>Allows filtering on <code>AvailabilityEndDate</code> of a ResaleAuthorization with date range as input</p>"""
    value_list: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter_value_list.ResaleAuthorizationAvailabilityEndDateFilterValueList"
    ]
    """<p>Allows filtering on <code>AvailabilityEndDate</code> of a ResaleAuthorization with date value as input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationAvailabilityEndDateFilter) -> dict:
    out: dict = {}
    if "date_range" in value:
        import capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter_date_range

        out["DateRange"] = (
            capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter_date_range._serialize_json(
                value["date_range"]
            )
        )
    if "value_list" in value:
        import capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.resale_authorization_availability_end_date_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out

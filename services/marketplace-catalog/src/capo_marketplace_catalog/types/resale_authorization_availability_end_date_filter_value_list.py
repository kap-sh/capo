"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationAvailabilityEndDateFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.date_time_iso8601

ResaleAuthorizationAvailabilityEndDateFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: ResaleAuthorizationAvailabilityEndDateFilterValueList,
) -> list:
    return list(value)

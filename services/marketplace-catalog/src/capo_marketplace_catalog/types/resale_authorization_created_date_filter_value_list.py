"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationCreatedDateFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.date_time_iso8601

ResaleAuthorizationCreatedDateFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.date_time_iso8601.DateTimeISO8601"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationCreatedDateFilterValueList) -> list:
    return list(value)

"""Generated from Smithy shape ``com.amazonaws.medialive#PurchaseOfferingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min1
    import capo_medialive.types.__string
    import capo_medialive.types.renewal_settings
    import capo_medialive.types.tags


class PurchaseOfferingRequest(TypedDict, closed=True):
    count: NotRequired["capo_medialive.types.__integer_min1.__integerMin1"]
    """Number of resources"""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """Name for the new reservation"""
    offering_id: "capo_medialive.types.__string.__string"
    """Offering to purchase, e.g. '87654321'"""
    renewal_settings: NotRequired[
        "capo_medialive.types.renewal_settings.RenewalSettings"
    ]
    """Renewal settings for the reservation"""
    request_id: NotRequired["capo_medialive.types.__string.__string"]
    """Unique request ID to be specified. This is needed to prevent retries from creating multiple resources."""
    start: NotRequired["capo_medialive.types.__string.__string"]
    """Requested reservation start time (UTC) in ISO-8601 format. The specified time must be between the first day of the current month and one year from now. If no value is given, the default is now."""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs"""


# --- restJson1 ser/de ---
def _serialize_json(value: PurchaseOfferingRequest) -> dict:
    out: dict = {}
    if "count" in value:
        out["count"] = value["count"]
    if "name" in value:
        out["name"] = value["name"]
    if "renewal_settings" in value:
        import capo_medialive.types.renewal_settings

        out["renewalSettings"] = capo_medialive.types.renewal_settings._serialize_json(
            value["renewal_settings"]
        )
    if "request_id" in value:
        out["requestId"] = value["request_id"]
    if "start" in value:
        out["start"] = value["start"]
    if "tags" in value:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._serialize_json(value["tags"])
    return out

"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateReservationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.renewal_settings


class UpdateReservationRequest(TypedDict, closed=True):
    name: NotRequired["capo_medialive.types.__string.__string"]
    """Name of the reservation"""
    renewal_settings: NotRequired[
        "capo_medialive.types.renewal_settings.RenewalSettings"
    ]
    """Renewal settings for the reservation"""
    reservation_id: "capo_medialive.types.__string.__string"
    """Unique reservation ID, e.g. '1234567'"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateReservationRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "renewal_settings" in value:
        import capo_medialive.types.renewal_settings

        out["renewalSettings"] = capo_medialive.types.renewal_settings._serialize_json(
            value["renewal_settings"]
        )
    return out

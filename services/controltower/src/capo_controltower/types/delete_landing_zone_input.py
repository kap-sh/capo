"""Generated from Smithy shape ``com.amazonaws.controltower#DeleteLandingZoneInput``."""

from typing_extensions import TypedDict


class DeleteLandingZoneInput(TypedDict, closed=True):
    landing_zone_identifier: "str"
    """<p>The unique identifier of the landing zone.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteLandingZoneInput) -> dict:
    out: dict = {}
    out["landingZoneIdentifier"] = value["landing_zone_identifier"]
    return out

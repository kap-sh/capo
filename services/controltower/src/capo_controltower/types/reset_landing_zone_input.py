"""Generated from Smithy shape ``com.amazonaws.controltower#ResetLandingZoneInput``."""

from typing_extensions import TypedDict


class ResetLandingZoneInput(TypedDict, closed=True):
    landing_zone_identifier: "str"
    """<p>The unique identifier of the landing zone.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResetLandingZoneInput) -> dict:
    out: dict = {}
    out["landingZoneIdentifier"] = value["landing_zone_identifier"]
    return out

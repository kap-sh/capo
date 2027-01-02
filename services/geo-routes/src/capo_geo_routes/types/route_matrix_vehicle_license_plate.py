"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixVehicleLicensePlate``."""

from typing_extensions import NotRequired, TypedDict


class RouteMatrixVehicleLicensePlate(TypedDict, closed=True):
    last_character: NotRequired["str"]
    """<p>The last character of the License Plate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixVehicleLicensePlate) -> dict:
    out: dict = {}
    if "last_character" in value:
        out["LastCharacter"] = value["last_character"]
    return out

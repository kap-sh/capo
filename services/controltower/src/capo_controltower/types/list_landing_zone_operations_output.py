"""Generated from Smithy shape ``com.amazonaws.controltower#ListLandingZoneOperationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.landing_zone_operations


class ListLandingZoneOperationsOutput(TypedDict, closed=True):
    landing_zone_operations: (
        "capo_controltower.types.landing_zone_operations.LandingZoneOperations"
    )
    """<p>Lists landing zone operations.</p>"""
    next_token: NotRequired["str"]
    """<p>Retrieves the next page of results. If the string is empty, the response is the end of the results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLandingZoneOperationsOutput:
    out: ListLandingZoneOperationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("landingZoneOperations") is not None:
        import capo_controltower.types.landing_zone_operations

        out["landing_zone_operations"] = (
            capo_controltower.types.landing_zone_operations._deserialize_json(
                data["landingZoneOperations"]
            )
        )
    else:
        out["landing_zone_operations"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

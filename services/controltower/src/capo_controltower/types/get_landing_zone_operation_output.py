"""Generated from Smithy shape ``com.amazonaws.controltower#GetLandingZoneOperationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_controltower.errors import DeserializationError

if TYPE_CHECKING:
    import capo_controltower.types.landing_zone_operation_detail


class GetLandingZoneOperationOutput(TypedDict, closed=True):
    operation_details: "capo_controltower.types.landing_zone_operation_detail.LandingZoneOperationDetail"
    """<p>Details about a landing zone operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLandingZoneOperationOutput:
    out: GetLandingZoneOperationOutput = {}  # type: ignore[typeddict-item]
    if data.get("operationDetails") is not None:
        import capo_controltower.types.landing_zone_operation_detail

        out["operation_details"] = (
            capo_controltower.types.landing_zone_operation_detail._deserialize_json(
                data["operationDetails"]
            )
        )
    else:
        raise DeserializationError(
            "GetLandingZoneOperationOutput.operation_details required"
        )
    return out

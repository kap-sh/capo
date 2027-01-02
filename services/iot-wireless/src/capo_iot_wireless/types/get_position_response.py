"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetPositionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.accuracy
    import capo_iot_wireless.types.iso_date_time_string
    import capo_iot_wireless.types.position_coordinate
    import capo_iot_wireless.types.position_solver_provider
    import capo_iot_wireless.types.position_solver_type
    import capo_iot_wireless.types.position_solver_version


class GetPositionResponse(TypedDict, closed=True):
    position: NotRequired[
        "capo_iot_wireless.types.position_coordinate.PositionCoordinate"
    ]
    """<p>The position information of the resource.</p>"""
    accuracy: NotRequired["capo_iot_wireless.types.accuracy.Accuracy"]
    """<p>The accuracy of the estimated position in meters. An empty value indicates that no position data is available. A value of ‘0.0’ value indicates that position data is available. This data corresponds to the position information that you specified instead of the position computed by solver.</p>"""
    solver_type: NotRequired[
        "capo_iot_wireless.types.position_solver_type.PositionSolverType"
    ]
    """<p>The type of solver used to identify the position of the resource.</p>"""
    solver_provider: NotRequired[
        "capo_iot_wireless.types.position_solver_provider.PositionSolverProvider"
    ]
    """<p>The vendor of the positioning solver.</p>"""
    solver_version: NotRequired[
        "capo_iot_wireless.types.position_solver_version.PositionSolverVersion"
    ]
    """<p>The version of the positioning solver.</p>"""
    timestamp: NotRequired[
        "capo_iot_wireless.types.iso_date_time_string.ISODateTimeString"
    ]
    """<p>The timestamp at which the device's position was determined.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPositionResponse:
    out: GetPositionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Position") is not None:
        import capo_iot_wireless.types.position_coordinate

        out["position"] = capo_iot_wireless.types.position_coordinate._deserialize_json(
            data["Position"]
        )
    if data.get("Accuracy") is not None:
        import capo_iot_wireless.types.accuracy

        out["accuracy"] = capo_iot_wireless.types.accuracy._deserialize_json(
            data["Accuracy"]
        )
    if data.get("SolverType") is not None:
        import capo_iot_wireless.types.position_solver_type

        out["solver_type"] = (
            capo_iot_wireless.types.position_solver_type._deserialize_json(
                data["SolverType"]
            )
        )
    if data.get("SolverProvider") is not None:
        import capo_iot_wireless.types.position_solver_provider

        out["solver_provider"] = (
            capo_iot_wireless.types.position_solver_provider._deserialize_json(
                data["SolverProvider"]
            )
        )
    if data.get("SolverVersion") is not None:
        out["solver_version"] = data["SolverVersion"]
    if data.get("Timestamp") is not None:
        out["timestamp"] = data["Timestamp"]
    return out

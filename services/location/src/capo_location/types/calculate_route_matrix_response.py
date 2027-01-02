"""Generated from Smithy shape ``com.amazonaws.location#CalculateRouteMatrixResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_location.errors import DeserializationError

if TYPE_CHECKING:
    import capo_location.types.calculate_route_matrix_summary
    import capo_location.types.position_list
    import capo_location.types.route_matrix


class CalculateRouteMatrixResponse(TypedDict, closed=True):
    route_matrix: "capo_location.types.route_matrix.RouteMatrix"
    """<p>The calculated route matrix containing the results for all pairs of <code>DeparturePositions</code> to <code>DestinationPositions</code>. Each row corresponds to one entry in <code>DeparturePositions</code>. Each entry in the row corresponds to the route from that entry in <code>DeparturePositions</code> to an entry in <code>DestinationPositions</code>. </p>"""
    snapped_departure_positions: NotRequired[
        "capo_location.types.position_list.PositionList"
    ]
    """<p>For routes calculated using an Esri route calculator resource, departure positions are snapped to the closest road. For Esri route calculator resources, this returns the list of departure/origin positions used for calculation of the <code>RouteMatrix</code>.</p>"""
    snapped_destination_positions: NotRequired[
        "capo_location.types.position_list.PositionList"
    ]
    """<p>The list of destination positions for the route matrix used for calculation of the <code>RouteMatrix</code>.</p>"""
    summary: (
        "capo_location.types.calculate_route_matrix_summary.CalculateRouteMatrixSummary"
    )
    """<p>Contains information about the route matrix, <code>DataSource</code>, <code>DistanceUnit</code>, <code>RouteCount</code> and <code>ErrorCount</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CalculateRouteMatrixResponse:
    out: CalculateRouteMatrixResponse = {}  # type: ignore[typeddict-item]
    if data.get("RouteMatrix") is not None:
        import capo_location.types.route_matrix

        out["route_matrix"] = capo_location.types.route_matrix._deserialize_json(
            data["RouteMatrix"]
        )
    else:
        out["route_matrix"] = []
    if data.get("SnappedDeparturePositions") is not None:
        import capo_location.types.position_list

        out["snapped_departure_positions"] = (
            capo_location.types.position_list._deserialize_json(
                data["SnappedDeparturePositions"]
            )
        )
    if data.get("SnappedDestinationPositions") is not None:
        import capo_location.types.position_list

        out["snapped_destination_positions"] = (
            capo_location.types.position_list._deserialize_json(
                data["SnappedDestinationPositions"]
            )
        )
    if data.get("Summary") is not None:
        import capo_location.types.calculate_route_matrix_summary

        out["summary"] = (
            capo_location.types.calculate_route_matrix_summary._deserialize_json(
                data["Summary"]
            )
        )
    else:
        raise DeserializationError("CalculateRouteMatrixResponse.summary required")
    return out


def _redact_sensitive(value: CalculateRouteMatrixResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "route_matrix" in value:
        import capo_location.types.route_matrix

        out["route_matrix"] = capo_location.types.route_matrix._redact_sensitive(
            value["route_matrix"]
        )
    if "snapped_departure_positions" in value:
        import capo_location.types.position_list

        out["snapped_departure_positions"] = (
            capo_location.types.position_list._redact_sensitive(
                value["snapped_departure_positions"]
            )
        )
    if "snapped_destination_positions" in value:
        import capo_location.types.position_list

        out["snapped_destination_positions"] = (
            capo_location.types.position_list._redact_sensitive(
                value["snapped_destination_positions"]
            )
        )
    return out

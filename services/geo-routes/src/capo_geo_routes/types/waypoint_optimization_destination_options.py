"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationDestinationOptions``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.duration_seconds
    import capo_geo_routes.types.heading
    import capo_geo_routes.types.timestamp_with_timezone_offset
    import capo_geo_routes.types.waypoint_id
    import capo_geo_routes.types.waypoint_optimization_access_hours
    import capo_geo_routes.types.waypoint_optimization_side_of_street_options


class WaypointOptimizationDestinationOptions(TypedDict, closed=True):
    access_hours: NotRequired[
        "capo_geo_routes.types.waypoint_optimization_access_hours.WaypointOptimizationAccessHours"
    ]
    """<p>Access hours corresponding to when a waypoint can be visited.</p>"""
    appointment_time: NotRequired[
        "capo_geo_routes.types.timestamp_with_timezone_offset.TimestampWithTimezoneOffset"
    ]
    """<p>Appointment time at the destination.</p>"""
    heading: "capo_geo_routes.types.heading.Heading"
    """<p>GPS Heading at the position.</p>"""
    id: NotRequired["capo_geo_routes.types.waypoint_id.WaypointId"]
    """<p>The waypoint Id.</p>"""
    service_duration: "capo_geo_routes.types.duration_seconds.DurationSeconds"
    """<p>Service time spent at the destination. At an appointment, the service time should be the appointment duration.</p> <p> <b>Unit</b>: <code>seconds</code> </p>"""
    side_of_street: NotRequired[
        "capo_geo_routes.types.waypoint_optimization_side_of_street_options.WaypointOptimizationSideOfStreetOptions"
    ]
    """<p>Options to configure matching the provided position to a side of the street.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationDestinationOptions) -> dict:
    out: dict = {}
    if "access_hours" in value:
        import capo_geo_routes.types.waypoint_optimization_access_hours

        out["AccessHours"] = (
            capo_geo_routes.types.waypoint_optimization_access_hours._serialize_json(
                value["access_hours"]
            )
        )
    if "appointment_time" in value:
        out["AppointmentTime"] = value["appointment_time"]
    out["Heading"] = (
        "NaN"
        if value.get("heading", 0) != value.get("heading", 0)
        else "Infinity"
        if value.get("heading", 0) == float("inf")
        else "-Infinity"
        if value.get("heading", 0) == float("-inf")
        else value.get("heading", 0)
    )
    if "id" in value:
        out["Id"] = value["id"]
    out["ServiceDuration"] = value.get("service_duration", 0)
    if "side_of_street" in value:
        import capo_geo_routes.types.waypoint_optimization_side_of_street_options

        out["SideOfStreet"] = (
            capo_geo_routes.types.waypoint_optimization_side_of_street_options._serialize_json(
                value["side_of_street"]
            )
        )
    return out


def _redact_sensitive(value: WaypointOptimizationDestinationOptions) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_hours" in value:
        import capo_geo_routes.types.waypoint_optimization_access_hours

        out["access_hours"] = (
            capo_geo_routes.types.waypoint_optimization_access_hours._redact_sensitive(
                value["access_hours"]
            )
        )
    if "appointment_time" in value:
        out["appointment_time"] = "*** Sensitive Data Redacted ***"
    if "heading" in value:
        out["heading"] = "*** Sensitive Data Redacted ***"
    if "service_duration" in value:
        out["service_duration"] = "*** Sensitive Data Redacted ***"
    if "side_of_street" in value:
        import capo_geo_routes.types.waypoint_optimization_side_of_street_options

        out["side_of_street"] = (
            capo_geo_routes.types.waypoint_optimization_side_of_street_options._redact_sensitive(
                value["side_of_street"]
            )
        )
    return out

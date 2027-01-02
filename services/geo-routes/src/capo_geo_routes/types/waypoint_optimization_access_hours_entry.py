"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationAccessHoursEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.day_of_week
    import capo_geo_routes.types.time_of_day


class WaypointOptimizationAccessHoursEntry(TypedDict, closed=True):
    day_of_week: "capo_geo_routes.types.day_of_week.DayOfWeek"
    """<p>Day of the week.</p>"""
    time_of_day: "capo_geo_routes.types.time_of_day.TimeOfDay"
    """<p>Time of the day.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationAccessHoursEntry) -> dict:
    out: dict = {}
    import capo_geo_routes.types.day_of_week

    out["DayOfWeek"] = capo_geo_routes.types.day_of_week._serialize_json(
        value["day_of_week"]
    )
    out["TimeOfDay"] = value["time_of_day"]
    return out


def _redact_sensitive(value: WaypointOptimizationAccessHoursEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "day_of_week" in value:
        out["day_of_week"] = "*** Sensitive Data Redacted ***"
    if "time_of_day" in value:
        out["time_of_day"] = "*** Sensitive Data Redacted ***"
    return out

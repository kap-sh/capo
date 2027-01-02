"""Generated from Smithy shape ``com.amazonaws.connect#EffectiveHoursOfOperations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_override_year_month_day_date_format
    import capo_connect.types.operational_hours


class EffectiveHoursOfOperations(TypedDict, closed=True):
    date: NotRequired[
        "capo_connect.types.hours_of_operation_override_year_month_day_date_format.HoursOfOperationOverrideYearMonthDayDateFormat"
    ]
    """<p>The date that the hours of operation or overrides applies to.</p>"""
    operational_hours: NotRequired[
        "capo_connect.types.operational_hours.OperationalHours"
    ]
    """<p>Information about the hours of operations with the effective override applied.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EffectiveHoursOfOperations:
    out: EffectiveHoursOfOperations = {}  # type: ignore[typeddict-item]
    if data.get("Date") is not None:
        out["date"] = data["Date"]
    if data.get("OperationalHours") is not None:
        import capo_connect.types.operational_hours

        out["operational_hours"] = (
            capo_connect.types.operational_hours._deserialize_json(
                data["OperationalHours"]
            )
        )
    return out

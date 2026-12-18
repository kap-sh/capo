"""Generated from Smithy shape ``com.amazonaws.connect#GetEffectiveHoursOfOperationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_id
    import capo_connect.types.hours_of_operation_override_year_month_day_date_format
    import capo_connect.types.instance_id


class GetEffectiveHoursOfOperationsRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance.</p>"""
    hours_of_operation_id: "capo_connect.types.hours_of_operation_id.HoursOfOperationId"
    """<p>The identifier for the hours of operation.</p>"""
    from_date: "capo_connect.types.hours_of_operation_override_year_month_day_date_format.HoursOfOperationOverrideYearMonthDayDateFormat"
    """<p>The date from when the hours of operation are listed.</p>"""
    to_date: "capo_connect.types.hours_of_operation_override_year_month_day_date_format.HoursOfOperationOverrideYearMonthDayDateFormat"
    """<p>The date until when the hours of operation are listed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetEffectiveHoursOfOperationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetEffectiveHoursOfOperationsRequest:
    out: GetEffectiveHoursOfOperationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("HoursOfOperationId") is not None:
        out["hours_of_operation_id"] = data["HoursOfOperationId"]
    else:
        out["hours_of_operation_id"] = ""
    if data.get("FromDate") is not None:
        out["from_date"] = data["FromDate"]
    else:
        out["from_date"] = ""
    if data.get("ToDate") is not None:
        out["to_date"] = data["ToDate"]
    else:
        out["to_date"] = ""
    return out

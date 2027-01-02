"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.common_human_readable_description
    import capo_connect.types.common_human_readable_name
    import capo_connect.types.hours_of_operation_id
    import capo_connect.types.hours_of_operation_override_config_list
    import capo_connect.types.hours_of_operation_override_id
    import capo_connect.types.hours_of_operation_override_year_month_day_date_format
    import capo_connect.types.override_type
    import capo_connect.types.recurrence_config


class HoursOfOperationOverride(TypedDict, closed=True):
    hours_of_operation_override_id: NotRequired[
        "capo_connect.types.hours_of_operation_override_id.HoursOfOperationOverrideId"
    ]
    """<p>The identifier for the hours of operation override.</p>"""
    hours_of_operation_id: NotRequired[
        "capo_connect.types.hours_of_operation_id.HoursOfOperationId"
    ]
    """<p>The identifier for the hours of operation.</p>"""
    hours_of_operation_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the hours of operation.</p>"""
    name: NotRequired[
        "capo_connect.types.common_human_readable_name.CommonHumanReadableName"
    ]
    """<p>The name of the hours of operation override.</p>"""
    description: NotRequired[
        "capo_connect.types.common_human_readable_description.CommonHumanReadableDescription"
    ]
    """<p>The description of the hours of operation override.</p>"""
    config: NotRequired[
        "capo_connect.types.hours_of_operation_override_config_list.HoursOfOperationOverrideConfigList"
    ]
    """<p>Configuration information for the hours of operation override: day, start time, and end time.</p>"""
    effective_from: NotRequired[
        "capo_connect.types.hours_of_operation_override_year_month_day_date_format.HoursOfOperationOverrideYearMonthDayDateFormat"
    ]
    """<p>The date from which the hours of operation override would be effective.</p>"""
    effective_till: NotRequired[
        "capo_connect.types.hours_of_operation_override_year_month_day_date_format.HoursOfOperationOverrideYearMonthDayDateFormat"
    ]
    """<p>The date until the hours of operation override is effective.</p>"""
    recurrence_config: NotRequired[
        "capo_connect.types.recurrence_config.RecurrenceConfig"
    ]
    """<p>Configuration for a recurring event.</p>"""
    override_type: NotRequired["capo_connect.types.override_type.OverrideType"]
    """<p>Whether the override will be defined as a <i>standard</i> or as a <i>recurring event</i>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HoursOfOperationOverride:
    out: HoursOfOperationOverride = {}  # type: ignore[typeddict-item]
    if data.get("HoursOfOperationOverrideId") is not None:
        out["hours_of_operation_override_id"] = data["HoursOfOperationOverrideId"]
    if data.get("HoursOfOperationId") is not None:
        out["hours_of_operation_id"] = data["HoursOfOperationId"]
    if data.get("HoursOfOperationArn") is not None:
        out["hours_of_operation_arn"] = data["HoursOfOperationArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Config") is not None:
        import capo_connect.types.hours_of_operation_override_config_list

        out["config"] = (
            capo_connect.types.hours_of_operation_override_config_list._deserialize_json(
                data["Config"]
            )
        )
    if data.get("EffectiveFrom") is not None:
        out["effective_from"] = data["EffectiveFrom"]
    if data.get("EffectiveTill") is not None:
        out["effective_till"] = data["EffectiveTill"]
    if data.get("RecurrenceConfig") is not None:
        import capo_connect.types.recurrence_config

        out["recurrence_config"] = (
            capo_connect.types.recurrence_config._deserialize_json(
                data["RecurrenceConfig"]
            )
        )
    if data.get("OverrideType") is not None:
        import capo_connect.types.override_type

        out["override_type"] = capo_connect.types.override_type._deserialize_json(
            data["OverrideType"]
        )
    return out

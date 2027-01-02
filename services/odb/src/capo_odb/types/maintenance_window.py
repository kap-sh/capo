"""Generated from Smithy shape ``com.amazonaws.odb#MaintenanceWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.days_of_week
    import capo_odb.types.hours_of_day
    import capo_odb.types.months
    import capo_odb.types.patching_mode_type
    import capo_odb.types.preference_type
    import capo_odb.types.weeks_of_month


class MaintenanceWindow(TypedDict, closed=True):
    custom_action_timeout_in_mins: NotRequired["int"]
    """<p>The custom action timeout in minutes for the maintenance window.</p>"""
    days_of_week: NotRequired["capo_odb.types.days_of_week.DaysOfWeek"]
    """<p>The days of the week when maintenance can be performed.</p>"""
    hours_of_day: NotRequired["capo_odb.types.hours_of_day.HoursOfDay"]
    """<p>The hours of the day when maintenance can be performed.</p>"""
    is_custom_action_timeout_enabled: NotRequired["bool"]
    """<p>Indicates whether custom action timeout is enabled for the maintenance window.</p>"""
    lead_time_in_weeks: NotRequired["int"]
    """<p>The lead time in weeks before the maintenance window.</p>"""
    months: NotRequired["capo_odb.types.months.Months"]
    """<p>The months when maintenance can be performed.</p>"""
    patching_mode: NotRequired["capo_odb.types.patching_mode_type.PatchingModeType"]
    """<p>The patching mode for the maintenance window.</p>"""
    preference: NotRequired["capo_odb.types.preference_type.PreferenceType"]
    """<p>The preference for the maintenance window scheduling.</p>"""
    skip_ru: NotRequired["bool"]
    """<p>Indicates whether to skip release updates during maintenance.</p>"""
    weeks_of_month: NotRequired["capo_odb.types.weeks_of_month.WeeksOfMonth"]
    """<p>The weeks of the month when maintenance can be performed.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MaintenanceWindow) -> dict:
    out: dict = {}
    if "custom_action_timeout_in_mins" in value:
        out["customActionTimeoutInMins"] = value["custom_action_timeout_in_mins"]
    if "days_of_week" in value:
        import capo_odb.types.days_of_week

        out["daysOfWeek"] = capo_odb.types.days_of_week._serialize_aws_json_1_0(
            value["days_of_week"]
        )
    if "hours_of_day" in value:
        import capo_odb.types.hours_of_day

        out["hoursOfDay"] = capo_odb.types.hours_of_day._serialize_aws_json_1_0(
            value["hours_of_day"]
        )
    if "is_custom_action_timeout_enabled" in value:
        out["isCustomActionTimeoutEnabled"] = value["is_custom_action_timeout_enabled"]
    if "lead_time_in_weeks" in value:
        out["leadTimeInWeeks"] = value["lead_time_in_weeks"]
    if "months" in value:
        import capo_odb.types.months

        out["months"] = capo_odb.types.months._serialize_aws_json_1_0(value["months"])
    if "patching_mode" in value:
        import capo_odb.types.patching_mode_type

        out["patchingMode"] = capo_odb.types.patching_mode_type._serialize_aws_json_1_0(
            value["patching_mode"]
        )
    if "preference" in value:
        import capo_odb.types.preference_type

        out["preference"] = capo_odb.types.preference_type._serialize_aws_json_1_0(
            value["preference"]
        )
    if "skip_ru" in value:
        out["skipRu"] = value["skip_ru"]
    if "weeks_of_month" in value:
        import capo_odb.types.weeks_of_month

        out["weeksOfMonth"] = capo_odb.types.weeks_of_month._serialize_aws_json_1_0(
            value["weeks_of_month"]
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> MaintenanceWindow:
    out: MaintenanceWindow = {}  # type: ignore[typeddict-item]
    if data.get("customActionTimeoutInMins") is not None:
        out["custom_action_timeout_in_mins"] = data["customActionTimeoutInMins"]
    if data.get("daysOfWeek") is not None:
        import capo_odb.types.days_of_week

        out["days_of_week"] = capo_odb.types.days_of_week._deserialize_aws_json_1_0(
            data["daysOfWeek"]
        )
    if data.get("hoursOfDay") is not None:
        import capo_odb.types.hours_of_day

        out["hours_of_day"] = capo_odb.types.hours_of_day._deserialize_aws_json_1_0(
            data["hoursOfDay"]
        )
    if data.get("isCustomActionTimeoutEnabled") is not None:
        out["is_custom_action_timeout_enabled"] = data["isCustomActionTimeoutEnabled"]
    if data.get("leadTimeInWeeks") is not None:
        out["lead_time_in_weeks"] = data["leadTimeInWeeks"]
    if data.get("months") is not None:
        import capo_odb.types.months

        out["months"] = capo_odb.types.months._deserialize_aws_json_1_0(data["months"])
    if data.get("patchingMode") is not None:
        import capo_odb.types.patching_mode_type

        out["patching_mode"] = (
            capo_odb.types.patching_mode_type._deserialize_aws_json_1_0(
                data["patchingMode"]
            )
        )
    if data.get("preference") is not None:
        import capo_odb.types.preference_type

        out["preference"] = capo_odb.types.preference_type._deserialize_aws_json_1_0(
            data["preference"]
        )
    if data.get("skipRu") is not None:
        out["skip_ru"] = data["skipRu"]
    if data.get("weeksOfMonth") is not None:
        import capo_odb.types.weeks_of_month

        out["weeks_of_month"] = capo_odb.types.weeks_of_month._deserialize_aws_json_1_0(
            data["weeksOfMonth"]
        )
    return out

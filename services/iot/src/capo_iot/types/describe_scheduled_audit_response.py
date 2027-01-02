"""Generated from Smithy shape ``com.amazonaws.iot#DescribeScheduledAuditResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_frequency
    import capo_iot.types.day_of_month
    import capo_iot.types.day_of_week
    import capo_iot.types.scheduled_audit_arn
    import capo_iot.types.scheduled_audit_name
    import capo_iot.types.target_audit_check_names


class DescribeScheduledAuditResponse(TypedDict, closed=True):
    frequency: NotRequired["capo_iot.types.audit_frequency.AuditFrequency"]
    """<p>How often the scheduled audit takes place, either one of <code>DAILY</code>, <code>WEEKLY</code>, <code>BIWEEKLY</code>, or <code>MONTHLY</code>. The start time of each audit is determined by the system.</p>"""
    day_of_month: NotRequired["capo_iot.types.day_of_month.DayOfMonth"]
    """<p>The day of the month on which the scheduled audit takes place. This is will be <code>1</code> through <code>31</code> or <code>LAST</code>. If days <code>29</code>-<code>31</code> are specified, and the month does not have that many days, the audit takes place on the <code>LAST</code> day of the month.</p>"""
    day_of_week: NotRequired["capo_iot.types.day_of_week.DayOfWeek"]
    """<p>The day of the week on which the scheduled audit takes place, either one of <code>SUN</code>, <code>MON</code>, <code>TUE</code>, <code>WED</code>, <code>THU</code>, <code>FRI</code>, or <code>SAT</code>.</p>"""
    target_check_names: NotRequired[
        "capo_iot.types.target_audit_check_names.TargetAuditCheckNames"
    ]
    """<p>Which checks are performed during the scheduled audit. Checks must be enabled for your account. (Use <code>DescribeAccountAuditConfiguration</code> to see the list of all checks, including those that are enabled or use <code>UpdateAccountAuditConfiguration</code> to select which checks are enabled.)</p>"""
    scheduled_audit_name: NotRequired[
        "capo_iot.types.scheduled_audit_name.ScheduledAuditName"
    ]
    """<p>The name of the scheduled audit.</p>"""
    scheduled_audit_arn: NotRequired[
        "capo_iot.types.scheduled_audit_arn.ScheduledAuditArn"
    ]
    """<p>The ARN of the scheduled audit.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeScheduledAuditResponse:
    out: DescribeScheduledAuditResponse = {}  # type: ignore[typeddict-item]
    if data.get("frequency") is not None:
        import capo_iot.types.audit_frequency

        out["frequency"] = capo_iot.types.audit_frequency._deserialize_json(
            data["frequency"]
        )
    if data.get("dayOfMonth") is not None:
        out["day_of_month"] = data["dayOfMonth"]
    if data.get("dayOfWeek") is not None:
        import capo_iot.types.day_of_week

        out["day_of_week"] = capo_iot.types.day_of_week._deserialize_json(
            data["dayOfWeek"]
        )
    if data.get("targetCheckNames") is not None:
        import capo_iot.types.target_audit_check_names

        out["target_check_names"] = (
            capo_iot.types.target_audit_check_names._deserialize_json(
                data["targetCheckNames"]
            )
        )
    if data.get("scheduledAuditName") is not None:
        out["scheduled_audit_name"] = data["scheduledAuditName"]
    if data.get("scheduledAuditArn") is not None:
        out["scheduled_audit_arn"] = data["scheduledAuditArn"]
    return out

"""Generated from Smithy shape ``com.amazonaws.budgets#Notification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.comparison_operator
    import capo_budgets.types.in_alarm_count
    import capo_budgets.types.notification_state
    import capo_budgets.types.notification_threshold
    import capo_budgets.types.notification_type
    import capo_budgets.types.threshold_type


class Notification(TypedDict, closed=True):
    notification_type: "capo_budgets.types.notification_type.NotificationType"
    """<p>Specifies whether the notification is for how much you have spent (<code>ACTUAL</code>) or for how much that you're forecasted to spend (<code>FORECASTED</code>).</p>"""
    comparison_operator: "capo_budgets.types.comparison_operator.ComparisonOperator"
    """<p>The comparison that's used for this notification.</p>"""
    threshold: "capo_budgets.types.notification_threshold.NotificationThreshold"
    """<p>The threshold that's associated with a notification. Thresholds are always a percentage, and many customers find value being alerted between 50% - 200% of the budgeted amount. The maximum limit for your threshold is 1,000,000% above the budgeted amount.</p>"""
    threshold_type: NotRequired["capo_budgets.types.threshold_type.ThresholdType"]
    """<p>The type of threshold for a notification. For <code>ABSOLUTE_VALUE</code> thresholds, Amazon Web Services notifies you when you go over or are forecasted to go over your total cost threshold. For <code>PERCENTAGE</code> thresholds, Amazon Web Services notifies you when you go over or are forecasted to go over a certain percentage of your forecasted spend. For example, if you have a budget for 200 dollars and you have a <code>PERCENTAGE</code> threshold of 80%, Amazon Web Services notifies you when you go over 160 dollars.</p>"""
    notification_state: NotRequired[
        "capo_budgets.types.notification_state.NotificationState"
    ]
    """<p>Specifies whether this notification is in alarm. If a budget notification is in the <code>ALARM</code> state, you passed the set threshold for the budget.</p>"""
    in_alarm_count: NotRequired["capo_budgets.types.in_alarm_count.InAlarmCount"]
    """<p>The number of budget limits that are at or above the notification threshold in the current period. Amazon Web Services Budgets returns this field only for a budget that has <code>BudgetLimitDimensions</code> set and uses the <code>PublicOnDemandCost</code> or <code>EstimatedContractedCost</code> metric. Amazon Web Services Budgets ignores this field in a request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Notification) -> dict:
    out: dict = {}
    import capo_budgets.types.notification_type

    out["NotificationType"] = (
        capo_budgets.types.notification_type._serialize_aws_json_1_1(
            value["notification_type"]
        )
    )
    import capo_budgets.types.comparison_operator

    out["ComparisonOperator"] = (
        capo_budgets.types.comparison_operator._serialize_aws_json_1_1(
            value["comparison_operator"]
        )
    )
    out["Threshold"] = (
        "NaN"
        if value.get("threshold", 0) != value.get("threshold", 0)
        else "Infinity"
        if value.get("threshold", 0) == float("inf")
        else "-Infinity"
        if value.get("threshold", 0) == float("-inf")
        else value.get("threshold", 0)
    )
    if "threshold_type" in value:
        import capo_budgets.types.threshold_type

        out["ThresholdType"] = (
            capo_budgets.types.threshold_type._serialize_aws_json_1_1(
                value["threshold_type"]
            )
        )
    if "notification_state" in value:
        import capo_budgets.types.notification_state

        out["NotificationState"] = (
            capo_budgets.types.notification_state._serialize_aws_json_1_1(
                value["notification_state"]
            )
        )
    if "in_alarm_count" in value:
        out["InAlarmCount"] = value["in_alarm_count"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Notification:
    out: Notification = {}  # type: ignore[typeddict-item]
    if data.get("NotificationType") is not None:
        import capo_budgets.types.notification_type

        out["notification_type"] = (
            capo_budgets.types.notification_type._deserialize_aws_json_1_1(
                data["NotificationType"]
            )
        )
    else:
        import typing

        out["notification_type"] = typing.cast(
            "capo_budgets.types.notification_type.NotificationType", ""
        )
    if data.get("ComparisonOperator") is not None:
        import capo_budgets.types.comparison_operator

        out["comparison_operator"] = (
            capo_budgets.types.comparison_operator._deserialize_aws_json_1_1(
                data["ComparisonOperator"]
            )
        )
    else:
        import typing

        out["comparison_operator"] = typing.cast(
            "capo_budgets.types.comparison_operator.ComparisonOperator", ""
        )
    if data.get("Threshold") is not None:
        out["threshold"] = float(data["Threshold"])
    else:
        out["threshold"] = 0
    if data.get("ThresholdType") is not None:
        import capo_budgets.types.threshold_type

        out["threshold_type"] = (
            capo_budgets.types.threshold_type._deserialize_aws_json_1_1(
                data["ThresholdType"]
            )
        )
    if data.get("NotificationState") is not None:
        import capo_budgets.types.notification_state

        out["notification_state"] = (
            capo_budgets.types.notification_state._deserialize_aws_json_1_1(
                data["NotificationState"]
            )
        )
    if data.get("InAlarmCount") is not None:
        out["in_alarm_count"] = data["InAlarmCount"]
    return out

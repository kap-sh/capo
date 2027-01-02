"""Generated from Smithy shape ``com.amazonaws.opensearch#ScheduledAutoTuneDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.auto_tune_date
    import capo_opensearch.types.scheduled_auto_tune_action_type
    import capo_opensearch.types.scheduled_auto_tune_description
    import capo_opensearch.types.scheduled_auto_tune_severity_type


class ScheduledAutoTuneDetails(TypedDict, closed=True):
    date: NotRequired["capo_opensearch.types.auto_tune_date.AutoTuneDate"]
    """<p>The date and time when the Auto-Tune action is scheduled for the domain.</p>"""
    action_type: NotRequired[
        "capo_opensearch.types.scheduled_auto_tune_action_type.ScheduledAutoTuneActionType"
    ]
    """<p>The type of Auto-Tune action.</p>"""
    action: NotRequired[
        "capo_opensearch.types.scheduled_auto_tune_description.ScheduledAutoTuneDescription"
    ]
    """<p>A description of the Auto-Tune action.</p>"""
    severity: NotRequired[
        "capo_opensearch.types.scheduled_auto_tune_severity_type.ScheduledAutoTuneSeverityType"
    ]
    """<p>The severity of the Auto-Tune action. Valid values are <code>LOW</code>, <code>MEDIUM</code>, and <code>HIGH</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScheduledAutoTuneDetails:
    out: ScheduledAutoTuneDetails = {}  # type: ignore[typeddict-item]
    if data.get("Date") is not None:
        import capo_opensearch.types.auto_tune_date

        out["date"] = capo_opensearch.types.auto_tune_date._deserialize_json(
            data["Date"]
        )
    if data.get("ActionType") is not None:
        import capo_opensearch.types.scheduled_auto_tune_action_type

        out["action_type"] = (
            capo_opensearch.types.scheduled_auto_tune_action_type._deserialize_json(
                data["ActionType"]
            )
        )
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    if data.get("Severity") is not None:
        import capo_opensearch.types.scheduled_auto_tune_severity_type

        out["severity"] = (
            capo_opensearch.types.scheduled_auto_tune_severity_type._deserialize_json(
                data["Severity"]
            )
        )
    return out

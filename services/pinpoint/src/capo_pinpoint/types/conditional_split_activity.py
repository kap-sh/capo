"""Generated from Smithy shape ``com.amazonaws.pinpoint#ConditionalSplitActivity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.condition
    import capo_pinpoint.types.wait_time


class ConditionalSplitActivity(TypedDict, closed=True):
    condition: NotRequired["capo_pinpoint.types.condition.Condition"]
    """<p>The conditions that define the paths for the activity, and the relationship between the conditions.</p>"""
    evaluation_wait_time: NotRequired["capo_pinpoint.types.wait_time.WaitTime"]
    """<p>The amount of time to wait before determining whether the conditions are met, or the date and time when Amazon Pinpoint determines whether the conditions are met.</p>"""
    false_activity: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the activity to perform if the conditions aren't met.</p>"""
    true_activity: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the activity to perform if the conditions are met.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionalSplitActivity) -> dict:
    out: dict = {}
    if "condition" in value:
        import capo_pinpoint.types.condition

        out["Condition"] = capo_pinpoint.types.condition._serialize_json(
            value["condition"]
        )
    if "evaluation_wait_time" in value:
        import capo_pinpoint.types.wait_time

        out["EvaluationWaitTime"] = capo_pinpoint.types.wait_time._serialize_json(
            value["evaluation_wait_time"]
        )
    if "false_activity" in value:
        out["FalseActivity"] = value["false_activity"]
    if "true_activity" in value:
        out["TrueActivity"] = value["true_activity"]
    return out


def _deserialize_json(data: dict) -> ConditionalSplitActivity:
    out: ConditionalSplitActivity = {}  # type: ignore[typeddict-item]
    if data.get("Condition") is not None:
        import capo_pinpoint.types.condition

        out["condition"] = capo_pinpoint.types.condition._deserialize_json(
            data["Condition"]
        )
    if data.get("EvaluationWaitTime") is not None:
        import capo_pinpoint.types.wait_time

        out["evaluation_wait_time"] = capo_pinpoint.types.wait_time._deserialize_json(
            data["EvaluationWaitTime"]
        )
    if data.get("FalseActivity") is not None:
        out["false_activity"] = data["FalseActivity"]
    if data.get("TrueActivity") is not None:
        out["true_activity"] = data["TrueActivity"]
    return out

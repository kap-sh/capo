"""Generated from Smithy shape ``com.amazonaws.pinpoint#MultiConditionalSplitActivity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.list_of_multi_conditional_branch
    import capo_pinpoint.types.wait_time


class MultiConditionalSplitActivity(TypedDict, closed=True):
    branches: NotRequired[
        "capo_pinpoint.types.list_of_multi_conditional_branch.ListOfMultiConditionalBranch"
    ]
    """<p>The paths for the activity, including the conditions for entering each path and the activity to perform for each path.</p>"""
    default_activity: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the activity to perform for participants who don't meet any of the conditions specified for other paths in the activity.</p>"""
    evaluation_wait_time: NotRequired["capo_pinpoint.types.wait_time.WaitTime"]
    """<p>The amount of time to wait or the date and time when Amazon Pinpoint determines whether the conditions are met.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MultiConditionalSplitActivity) -> dict:
    out: dict = {}
    if "branches" in value:
        import capo_pinpoint.types.list_of_multi_conditional_branch

        out["Branches"] = (
            capo_pinpoint.types.list_of_multi_conditional_branch._serialize_json(
                value["branches"]
            )
        )
    if "default_activity" in value:
        out["DefaultActivity"] = value["default_activity"]
    if "evaluation_wait_time" in value:
        import capo_pinpoint.types.wait_time

        out["EvaluationWaitTime"] = capo_pinpoint.types.wait_time._serialize_json(
            value["evaluation_wait_time"]
        )
    return out


def _deserialize_json(data: dict) -> MultiConditionalSplitActivity:
    out: MultiConditionalSplitActivity = {}  # type: ignore[typeddict-item]
    if data.get("Branches") is not None:
        import capo_pinpoint.types.list_of_multi_conditional_branch

        out["branches"] = (
            capo_pinpoint.types.list_of_multi_conditional_branch._deserialize_json(
                data["Branches"]
            )
        )
    if data.get("DefaultActivity") is not None:
        out["default_activity"] = data["DefaultActivity"]
    if data.get("EvaluationWaitTime") is not None:
        import capo_pinpoint.types.wait_time

        out["evaluation_wait_time"] = capo_pinpoint.types.wait_time._deserialize_json(
            data["EvaluationWaitTime"]
        )
    return out

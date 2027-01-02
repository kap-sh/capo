"""Generated from Smithy shape ``com.amazonaws.autoscaling#ActivityType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.activities
    import capo_auto_scaling.types.activity


class ActivityType(TypedDict, closed=True):
    activity: NotRequired["capo_auto_scaling.types.activity.Activity"]
    """<p>A scaling activity.</p>"""
    activities: NotRequired["capo_auto_scaling.types.activities.Activities"]
    """<p>The scaling activities related to terminating the instances from the Auto Scaling group.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ActivityType:
    out: ActivityType = {}  # type: ignore[typeddict-item]
    child_activity = el.find("Activity")
    if child_activity is not None:
        import capo_auto_scaling.types.activity

        out["activity"] = capo_auto_scaling.types.activity._deserialize_query(
            child_activity
        )
    child_activities = el.find("Activities")
    if child_activities is not None:
        import capo_auto_scaling.types.activities

        out["activities"] = capo_auto_scaling.types.activities._deserialize_query(
            child_activities
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.autoscaling#EnterStandbyAnswer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.activities


class EnterStandbyAnswer(TypedDict, closed=True):
    activities: NotRequired["capo_auto_scaling.types.activities.Activities"]
    """<p>The activities related to moving instances into <code>Standby</code> mode.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EnterStandbyAnswer:
    out: EnterStandbyAnswer = {}  # type: ignore[typeddict-item]
    child_activities = el.find("Activities")
    if child_activities is not None:
        import capo_auto_scaling.types.activities

        out["activities"] = capo_auto_scaling.types.activities._deserialize_query(
            child_activities
        )
    return out

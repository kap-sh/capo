"""Generated from Smithy shape ``com.amazonaws.emr#ListStepsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.marker
    import capo_emr.types.step_summary_list


class ListStepsOutput(TypedDict, closed=True):
    steps: NotRequired["capo_emr.types.step_summary_list.StepSummaryList"]
    """<p>The filtered list of steps for the cluster.</p>"""
    marker: NotRequired["capo_emr.types.marker.Marker"]
    """<p>The maximum number of steps that a single <code>ListSteps</code> action returns is 50. To return a longer list of steps, use multiple <code>ListSteps</code> actions along with the <code>Marker</code> parameter, which is a pagination token that indicates the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListStepsOutput:
    out: ListStepsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Steps") is not None:
        import capo_emr.types.step_summary_list

        out["steps"] = capo_emr.types.step_summary_list._deserialize_aws_json_1_1(
            data["Steps"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out

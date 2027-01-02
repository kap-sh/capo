"""Generated from Smithy shape ``com.amazonaws.iot#ListJobExecutionsForThingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_execution_summary_for_thing_list
    import capo_iot.types.next_token


class ListJobExecutionsForThingResponse(TypedDict, closed=True):
    execution_summaries: NotRequired[
        "capo_iot.types.job_execution_summary_for_thing_list.JobExecutionSummaryForThingList"
    ]
    """<p>A list of job execution summaries.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJobExecutionsForThingResponse:
    out: ListJobExecutionsForThingResponse = {}  # type: ignore[typeddict-item]
    if data.get("executionSummaries") is not None:
        import capo_iot.types.job_execution_summary_for_thing_list

        out["execution_summaries"] = (
            capo_iot.types.job_execution_summary_for_thing_list._deserialize_json(
                data["executionSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

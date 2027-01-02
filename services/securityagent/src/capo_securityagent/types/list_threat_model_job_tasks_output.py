"""Generated from Smithy shape ``com.amazonaws.securityagent#ListThreatModelJobTasksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.next_token
    import capo_securityagent.types.threat_model_job_task_summary_list


class ListThreatModelJobTasksOutput(TypedDict, closed=True):
    threat_model_job_task_summaries: NotRequired[
        "capo_securityagent.types.threat_model_job_task_summary_list.ThreatModelJobTaskSummaryList"
    ]
    """<p>The list of threat model job task summaries.</p>"""
    next_token: NotRequired["capo_securityagent.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThreatModelJobTasksOutput:
    out: ListThreatModelJobTasksOutput = {}  # type: ignore[typeddict-item]
    if data.get("threatModelJobTaskSummaries") is not None:
        import capo_securityagent.types.threat_model_job_task_summary_list

        out["threat_model_job_task_summaries"] = (
            capo_securityagent.types.threat_model_job_task_summary_list._deserialize_json(
                data["threatModelJobTaskSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

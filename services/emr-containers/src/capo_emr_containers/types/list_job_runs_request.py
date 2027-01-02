"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ListJobRunsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.date
    import capo_emr_containers.types.java_integer
    import capo_emr_containers.types.job_run_states
    import capo_emr_containers.types.next_token
    import capo_emr_containers.types.resource_id_string
    import capo_emr_containers.types.resource_name_string


class ListJobRunsRequest(TypedDict, closed=True):
    virtual_cluster_id: "capo_emr_containers.types.resource_id_string.ResourceIdString"
    """<p>The ID of the virtual cluster for which to list the job run. </p>"""
    created_before: NotRequired["capo_emr_containers.types.date.Date"]
    """<p>The date and time before which the job runs were submitted.</p>"""
    created_after: NotRequired["capo_emr_containers.types.date.Date"]
    """<p>The date and time after which the job runs were submitted.</p>"""
    name: NotRequired[
        "capo_emr_containers.types.resource_name_string.ResourceNameString"
    ]
    """<p>The name of the job run.</p>"""
    states: NotRequired["capo_emr_containers.types.job_run_states.JobRunStates"]
    """<p>The states of the job run.</p>"""
    max_results: NotRequired["capo_emr_containers.types.java_integer.JavaInteger"]
    """<p>The maximum number of job runs that can be listed.</p>"""
    next_token: NotRequired["capo_emr_containers.types.next_token.NextToken"]
    """<p>The token for the next set of job runs to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListJobRunsRequest) -> dict:
    out: dict = {}
    return out

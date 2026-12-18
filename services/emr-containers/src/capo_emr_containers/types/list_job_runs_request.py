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
def serialize_json(value: ListJobRunsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListJobRunsRequest:
    out: ListJobRunsRequest = {}  # type: ignore[typeddict-item]
    if data.get("virtualClusterId") is not None:
        out["virtual_cluster_id"] = data["virtualClusterId"]
    else:
        out["virtual_cluster_id"] = ""
    if data.get("createdBefore") is not None:
        import capo_emr_containers.types.date

        out["created_before"] = capo_emr_containers.types.date.deserialize_json(
            data["createdBefore"]
        )
    if data.get("createdAfter") is not None:
        import capo_emr_containers.types.date

        out["created_after"] = capo_emr_containers.types.date.deserialize_json(
            data["createdAfter"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("states") is not None:
        import capo_emr_containers.types.job_run_states

        out["states"] = capo_emr_containers.types.job_run_states.deserialize_json(
            data["states"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

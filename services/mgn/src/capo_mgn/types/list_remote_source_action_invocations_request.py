"""Generated from Smithy shape ``com.amazonaws.mgn#ListRemoteSourceActionInvocationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.list_remote_source_action_invocations_request_filters
    import capo_mgn.types.max_results_type
    import capo_mgn.types.pagination_token
    import capo_mgn.types.remote_source_action_job_id


class ListRemoteSourceActionInvocationsRequest(TypedDict, closed=True):
    remote_source_action_job_id: (
        "capo_mgn.types.remote_source_action_job_id.RemoteSourceActionJobID"
    )
    """<p>The unique identifier of the job to list invocations for.</p>"""
    filters: NotRequired[
        "capo_mgn.types.list_remote_source_action_invocations_request_filters.ListRemoteSourceActionInvocationsRequestFilters"
    ]
    """<p>Filters to apply when listing invocations, such as source server or status.</p>"""
    max_results: NotRequired["capo_mgn.types.max_results_type.MaxResultsType"]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>The token for the next page of results.</p>"""
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Account ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListRemoteSourceActionInvocationsRequest) -> dict:
    out: dict = {}
    out["remoteSourceActionJobID"] = value["remote_source_action_job_id"]
    if "filters" in value:
        import capo_mgn.types.list_remote_source_action_invocations_request_filters

        out["filters"] = (
            capo_mgn.types.list_remote_source_action_invocations_request_filters._serialize_json(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "account_id" in value:
        out["accountID"] = value["account_id"]
    return out

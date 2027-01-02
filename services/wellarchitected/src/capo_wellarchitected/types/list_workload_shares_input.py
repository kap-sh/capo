"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListWorkloadSharesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.share_status
    import capo_wellarchitected.types.shared_with_prefix
    import capo_wellarchitected.types.workload_id


class ListWorkloadSharesInput(TypedDict, closed=True):
    workload_id: "capo_wellarchitected.types.workload_id.WorkloadId"
    shared_with_prefix: NotRequired[
        "capo_wellarchitected.types.shared_with_prefix.SharedWithPrefix"
    ]
    """<p>The Amazon Web Services account ID, organization ID, or organizational unit (OU) ID with which the workload is shared.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for this request.</p>"""
    status: NotRequired["capo_wellarchitected.types.share_status.ShareStatus"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListWorkloadSharesInput) -> dict:
    out: dict = {}
    return out

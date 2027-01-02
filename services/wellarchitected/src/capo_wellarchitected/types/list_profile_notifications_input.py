"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListProfileNotificationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.workload_id


class ListProfileNotificationsInput(TypedDict, closed=True):
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListProfileNotificationsInput) -> dict:
    out: dict = {}
    return out

"""Generated from Smithy shape ``com.amazonaws.batch#ListJobsByConsumableResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.list_jobs_by_consumable_resource_summary_list
    import capo_batch.types.string


class ListJobsByConsumableResourceResponse(TypedDict, closed=True):
    jobs: NotRequired[
        "capo_batch.types.list_jobs_by_consumable_resource_summary_list.ListJobsByConsumableResourceSummaryList"
    ]
    """<p>The list of jobs that require the specified consumable resources.</p>"""
    next_token: NotRequired["capo_batch.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListJobsByConsumableResource</code> request. When the results of a <code>ListJobsByConsumableResource</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJobsByConsumableResourceResponse:
    out: ListJobsByConsumableResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobs") is not None:
        import capo_batch.types.list_jobs_by_consumable_resource_summary_list

        out["jobs"] = (
            capo_batch.types.list_jobs_by_consumable_resource_summary_list._deserialize_json(
                data["jobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

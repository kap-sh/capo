"""Generated from Smithy shape ``com.amazonaws.batch#ListConsumableResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.consumable_resource_summary_list
    import capo_batch.types.string


class ListConsumableResourcesResponse(TypedDict, closed=True):
    consumable_resources: NotRequired[
        "capo_batch.types.consumable_resource_summary_list.ConsumableResourceSummaryList"
    ]
    """<p>A list of consumable resources that match the request.</p>"""
    next_token: NotRequired["capo_batch.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListConsumableResources</code> request. When the results of a <code>ListConsumableResources</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConsumableResourcesResponse:
    out: ListConsumableResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("consumableResources") is not None:
        import capo_batch.types.consumable_resource_summary_list

        out["consumable_resources"] = (
            capo_batch.types.consumable_resource_summary_list._deserialize_json(
                data["consumableResources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

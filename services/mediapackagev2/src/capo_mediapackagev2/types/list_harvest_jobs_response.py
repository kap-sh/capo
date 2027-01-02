"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ListHarvestJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.harvest_jobs_list


class ListHarvestJobsResponse(TypedDict, closed=True):
    items: NotRequired["capo_mediapackagev2.types.harvest_jobs_list.HarvestJobsList"]
    """<p>An array of harvest job objects that match the specified criteria.</p>"""
    next_token: NotRequired["str"]
    """<p>A token used for pagination. Include this value in subsequent requests to retrieve the next set of results. If null, there are no more results to retrieve.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListHarvestJobsResponse:
    out: ListHarvestJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_mediapackagev2.types.harvest_jobs_list

        out["items"] = capo_mediapackagev2.types.harvest_jobs_list._deserialize_json(
            data["Items"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

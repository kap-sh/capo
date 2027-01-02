"""Generated from Smithy shape ``com.amazonaws.mediapackage#ListHarvestJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__list_of_harvest_job
    import capo_mediapackage.types.__string


class ListHarvestJobsResponse(TypedDict, closed=True):
    harvest_jobs: NotRequired[
        "capo_mediapackage.types.__list_of_harvest_job.__listOfHarvestJob"
    ]
    """A list of HarvestJob records."""
    next_token: NotRequired["capo_mediapackage.types.__string.__string"]
    """A token that can be used to resume pagination from the end of the collection."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListHarvestJobsResponse:
    out: ListHarvestJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("harvestJobs") is not None:
        import capo_mediapackage.types.__list_of_harvest_job

        out["harvest_jobs"] = (
            capo_mediapackage.types.__list_of_harvest_job._deserialize_json(
                data["harvestJobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

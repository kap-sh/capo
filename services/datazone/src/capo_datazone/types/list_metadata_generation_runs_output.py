"""Generated from Smithy shape ``com.amazonaws.datazone#ListMetadataGenerationRunsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.metadata_generation_runs
    import capo_datazone.types.pagination_token


class ListMetadataGenerationRunsOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_datazone.types.metadata_generation_runs.MetadataGenerationRuns"
    ]
    """<p>The results of the ListMetadataGenerationRuns action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of metadata generation runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of metadata generation runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMetadataGenerationRunsOutput:
    out: ListMetadataGenerationRunsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.metadata_generation_runs

        out["items"] = capo_datazone.types.metadata_generation_runs._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

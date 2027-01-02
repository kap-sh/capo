"""Generated from Smithy shape ``com.amazonaws.bedrock#ListModelCustomizationJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.model_customization_job_summaries
    import capo_bedrock.types.pagination_token


class ListModelCustomizationJobsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, use this token when making another request in the <code>nextToken</code> field to return the next batch of results.</p>"""
    model_customization_job_summaries: NotRequired[
        "capo_bedrock.types.model_customization_job_summaries.ModelCustomizationJobSummaries"
    ]
    """<p>Job summaries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListModelCustomizationJobsResponse:
    out: ListModelCustomizationJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("modelCustomizationJobSummaries") is not None:
        import capo_bedrock.types.model_customization_job_summaries

        out["model_customization_job_summaries"] = (
            capo_bedrock.types.model_customization_job_summaries._deserialize_json(
                data["modelCustomizationJobSummaries"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.bedrock#ListImportedModelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.imported_model_summary_list
    import capo_bedrock.types.pagination_token


class ListImportedModelsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, use this token when making another request in the <code>nextToken</code> field to return the next batch of results.</p>"""
    model_summaries: NotRequired[
        "capo_bedrock.types.imported_model_summary_list.ImportedModelSummaryList"
    ]
    """<p>Model summaries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListImportedModelsResponse:
    out: ListImportedModelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("modelSummaries") is not None:
        import capo_bedrock.types.imported_model_summary_list

        out["model_summaries"] = (
            capo_bedrock.types.imported_model_summary_list._deserialize_json(
                data["modelSummaries"]
            )
        )
    return out

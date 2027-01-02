"""Generated from Smithy shape ``com.amazonaws.osis#ListPipelinesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.next_token
    import capo_osis.types.pipeline_summary_list


class ListPipelinesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_osis.types.next_token.NextToken"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""
    pipelines: NotRequired["capo_osis.types.pipeline_summary_list.PipelineSummaryList"]
    """<p>A list of all existing Data Prepper pipelines.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPipelinesResponse:
    out: ListPipelinesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Pipelines") is not None:
        import capo_osis.types.pipeline_summary_list

        out["pipelines"] = capo_osis.types.pipeline_summary_list._deserialize_json(
            data["Pipelines"]
        )
    return out

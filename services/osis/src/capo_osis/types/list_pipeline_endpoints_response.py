"""Generated from Smithy shape ``com.amazonaws.osis#ListPipelineEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.next_token
    import capo_osis.types.pipeline_endpoints_summary_list


class ListPipelineEndpointsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_osis.types.next_token.NextToken"]
    """<p>When <code>NextToken</code> is returned, there are more results available. The value of <code>NextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""
    pipeline_endpoints: NotRequired[
        "capo_osis.types.pipeline_endpoints_summary_list.PipelineEndpointsSummaryList"
    ]
    """<p>A list of pipeline endpoints.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPipelineEndpointsResponse:
    out: ListPipelineEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PipelineEndpoints") is not None:
        import capo_osis.types.pipeline_endpoints_summary_list

        out["pipeline_endpoints"] = (
            capo_osis.types.pipeline_endpoints_summary_list._deserialize_json(
                data["PipelineEndpoints"]
            )
        )
    return out

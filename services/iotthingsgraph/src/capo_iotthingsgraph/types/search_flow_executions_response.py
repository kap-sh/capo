"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SearchFlowExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.flow_execution_summaries
    import capo_iotthingsgraph.types.next_token


class SearchFlowExecutionsResponse(TypedDict, closed=True):
    summaries: NotRequired[
        "capo_iotthingsgraph.types.flow_execution_summaries.FlowExecutionSummaries"
    ]
    """<p>An array of objects that contain summary information about each workflow execution in the result set.</p>"""
    next_token: NotRequired["capo_iotthingsgraph.types.next_token.NextToken"]
    """<p>The string to specify as <code>nextToken</code> when you request the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchFlowExecutionsResponse:
    out: SearchFlowExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("summaries") is not None:
        import capo_iotthingsgraph.types.flow_execution_summaries

        out["summaries"] = (
            capo_iotthingsgraph.types.flow_execution_summaries._deserialize_aws_json_1_1(
                data["summaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

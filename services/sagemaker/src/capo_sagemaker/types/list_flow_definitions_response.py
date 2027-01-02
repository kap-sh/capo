"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListFlowDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.flow_definition_summaries
    import capo_sagemaker.types.next_token


class ListFlowDefinitionsResponse(TypedDict, closed=True):
    flow_definition_summaries: NotRequired[
        "capo_sagemaker.types.flow_definition_summaries.FlowDefinitionSummaries"
    ]
    """<p>An array of objects describing the flow definitions.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token to resume pagination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFlowDefinitionsResponse:
    out: ListFlowDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FlowDefinitionSummaries") is not None:
        import capo_sagemaker.types.flow_definition_summaries

        out["flow_definition_summaries"] = (
            capo_sagemaker.types.flow_definition_summaries._deserialize_aws_json_1_1(
                data["FlowDefinitionSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

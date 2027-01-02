"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListEvaluatorsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.evaluator_summary_list


class ListEvaluatorsResponse(TypedDict, closed=True):
    evaluators: "capo_bedrock_agentcore_control.types.evaluator_summary_list.EvaluatorSummaryList"
    """<p> The list of evaluator summaries containing basic information about each evaluator. </p>"""
    next_token: NotRequired["str"]
    """<p> The pagination token to use in a subsequent request to retrieve the next page of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEvaluatorsResponse:
    out: ListEvaluatorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("evaluators") is not None:
        import capo_bedrock_agentcore_control.types.evaluator_summary_list

        out["evaluators"] = (
            capo_bedrock_agentcore_control.types.evaluator_summary_list._deserialize_json(
                data["evaluators"]
            )
        )
    else:
        out["evaluators"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListEvaluatorsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "evaluators" in value:
        import capo_bedrock_agentcore_control.types.evaluator_summary_list

        out["evaluators"] = (
            capo_bedrock_agentcore_control.types.evaluator_summary_list._redact_sensitive(
                value["evaluators"]
            )
        )
    return out

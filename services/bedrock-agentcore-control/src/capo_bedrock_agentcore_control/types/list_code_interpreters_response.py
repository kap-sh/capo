"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListCodeInterpretersResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.code_interpreter_summaries
    import capo_bedrock_agentcore_control.types.next_token


class ListCodeInterpretersResponse(TypedDict, closed=True):
    code_interpreter_summaries: "capo_bedrock_agentcore_control.types.code_interpreter_summaries.CodeInterpreterSummaries"
    """<p>The list of code interpreter summaries.</p>"""
    next_token: NotRequired["capo_bedrock_agentcore_control.types.next_token.NextToken"]
    """<p>A token to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCodeInterpretersResponse:
    out: ListCodeInterpretersResponse = {}  # type: ignore[typeddict-item]
    if data.get("codeInterpreterSummaries") is not None:
        import capo_bedrock_agentcore_control.types.code_interpreter_summaries

        out["code_interpreter_summaries"] = (
            capo_bedrock_agentcore_control.types.code_interpreter_summaries._deserialize_json(
                data["codeInterpreterSummaries"]
            )
        )
    else:
        out["code_interpreter_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListCodeInterpretersResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "code_interpreter_summaries" in value:
        import capo_bedrock_agentcore_control.types.code_interpreter_summaries

        out["code_interpreter_summaries"] = (
            capo_bedrock_agentcore_control.types.code_interpreter_summaries._redact_sensitive(
                value["code_interpreter_summaries"]
            )
        )
    return out

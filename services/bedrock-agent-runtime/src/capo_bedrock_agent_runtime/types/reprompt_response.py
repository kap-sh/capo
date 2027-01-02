"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RepromptResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.source


class RepromptResponse(TypedDict, closed=True):
    text: NotRequired["str"]
    """<p>The text reprompting the input.</p>"""
    source: NotRequired["capo_bedrock_agent_runtime.types.source.Source"]
    """<p>Specifies what output is prompting the agent to reprompt the input.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RepromptResponse:
    out: RepromptResponse = {}  # type: ignore[typeddict-item]
    if data.get("text") is not None:
        out["text"] = data["text"]
    if data.get("source") is not None:
        import capo_bedrock_agent_runtime.types.source

        out["source"] = capo_bedrock_agent_runtime.types.source._deserialize_json(
            data["source"]
        )
    return out

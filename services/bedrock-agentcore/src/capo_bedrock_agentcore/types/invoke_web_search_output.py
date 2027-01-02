"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#InvokeWebSearchOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.web_search_result_list


class InvokeWebSearchOutput(TypedDict, closed=True):
    results: "capo_bedrock_agentcore.types.web_search_result_list.WebSearchResultList"
    """<p>The search results, in ranked order.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvokeWebSearchOutput:
    out: InvokeWebSearchOutput = {}  # type: ignore[typeddict-item]
    if data.get("results") is not None:
        import capo_bedrock_agentcore.types.web_search_result_list

        out["results"] = (
            capo_bedrock_agentcore.types.web_search_result_list._deserialize_json(
                data["results"]
            )
        )
    else:
        out["results"] = []
    return out

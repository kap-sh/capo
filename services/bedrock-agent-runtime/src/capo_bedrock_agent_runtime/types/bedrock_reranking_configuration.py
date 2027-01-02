"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#BedrockRerankingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.bedrock_reranking_model_configuration


class BedrockRerankingConfiguration(TypedDict, closed=True):
    number_of_results: NotRequired["int"]
    """<p>The number of results to return after reranking.</p>"""
    model_configuration: "capo_bedrock_agent_runtime.types.bedrock_reranking_model_configuration.BedrockRerankingModelConfiguration"
    """<p>Contains configurations for a reranker model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BedrockRerankingConfiguration) -> dict:
    out: dict = {}
    if "number_of_results" in value:
        out["numberOfResults"] = value["number_of_results"]
    import capo_bedrock_agent_runtime.types.bedrock_reranking_model_configuration

    out["modelConfiguration"] = (
        capo_bedrock_agent_runtime.types.bedrock_reranking_model_configuration._serialize_json(
            value["model_configuration"]
        )
    )
    return out

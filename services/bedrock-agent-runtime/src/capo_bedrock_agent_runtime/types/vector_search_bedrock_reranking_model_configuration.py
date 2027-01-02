"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#VectorSearchBedrockRerankingModelConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.additional_model_request_fields
    import capo_bedrock_agent_runtime.types.bedrock_reranking_model_arn


class VectorSearchBedrockRerankingModelConfiguration(TypedDict, closed=True):
    model_arn: "capo_bedrock_agent_runtime.types.bedrock_reranking_model_arn.BedrockRerankingModelArn"
    """<p>The ARN of the reranker model to use.</p>"""
    additional_model_request_fields: NotRequired[
        "capo_bedrock_agent_runtime.types.additional_model_request_fields.AdditionalModelRequestFields"
    ]
    """<p>A JSON object whose keys are request fields for the model and whose values are values for those fields.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VectorSearchBedrockRerankingModelConfiguration) -> dict:
    out: dict = {}
    out["modelArn"] = value["model_arn"]
    if "additional_model_request_fields" in value:
        import capo_bedrock_agent_runtime.types.additional_model_request_fields

        out["additionalModelRequestFields"] = (
            capo_bedrock_agent_runtime.types.additional_model_request_fields._serialize_json(
                value["additional_model_request_fields"]
            )
        )
    return out

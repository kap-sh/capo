"""Generated from Smithy shape ``com.amazonaws.bedrock#EvaluationModelConfigSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.evaluation_bedrock_model_identifiers
    import capo_bedrock.types.evaluation_precomputed_inference_source_identifiers


class EvaluationModelConfigSummary(TypedDict, closed=True):
    bedrock_model_identifiers: NotRequired[
        "capo_bedrock.types.evaluation_bedrock_model_identifiers.EvaluationBedrockModelIdentifiers"
    ]
    """<p>The Amazon Resource Names (ARNs) of the models used for the evaluation job.</p>"""
    precomputed_inference_source_identifiers: NotRequired[
        "capo_bedrock.types.evaluation_precomputed_inference_source_identifiers.EvaluationPrecomputedInferenceSourceIdentifiers"
    ]
    """<p>A label that identifies the models used for a model evaluation job where you provide your own inference response data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationModelConfigSummary:
    out: EvaluationModelConfigSummary = {}  # type: ignore[typeddict-item]
    if data.get("bedrockModelIdentifiers") is not None:
        import capo_bedrock.types.evaluation_bedrock_model_identifiers

        out["bedrock_model_identifiers"] = (
            capo_bedrock.types.evaluation_bedrock_model_identifiers._deserialize_json(
                data["bedrockModelIdentifiers"]
            )
        )
    if data.get("precomputedInferenceSourceIdentifiers") is not None:
        import capo_bedrock.types.evaluation_precomputed_inference_source_identifiers

        out["precomputed_inference_source_identifiers"] = (
            capo_bedrock.types.evaluation_precomputed_inference_source_identifiers._deserialize_json(
                data["precomputedInferenceSourceIdentifiers"]
            )
        )
    return out

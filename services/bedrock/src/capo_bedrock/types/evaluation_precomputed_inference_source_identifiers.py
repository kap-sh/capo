"""Generated from Smithy shape ``com.amazonaws.bedrock#EvaluationPrecomputedInferenceSourceIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.evaluation_precomputed_inference_source_identifier

EvaluationPrecomputedInferenceSourceIdentifiers: TypeAlias = list[
    "capo_bedrock.types.evaluation_precomputed_inference_source_identifier.EvaluationPrecomputedInferenceSourceIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationPrecomputedInferenceSourceIdentifiers:
    return [item for item in data if item is not None]

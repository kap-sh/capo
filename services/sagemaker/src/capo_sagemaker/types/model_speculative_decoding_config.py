"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelSpeculativeDecodingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_speculative_decoding_technique
    import capo_sagemaker.types.model_speculative_decoding_training_data_source


class ModelSpeculativeDecodingConfig(TypedDict, closed=True):
    technique: NotRequired[
        "capo_sagemaker.types.model_speculative_decoding_technique.ModelSpeculativeDecodingTechnique"
    ]
    """<p>The speculative decoding technique to apply during model optimization.</p>"""
    training_data_source: NotRequired[
        "capo_sagemaker.types.model_speculative_decoding_training_data_source.ModelSpeculativeDecodingTrainingDataSource"
    ]
    """<p>The location of the training data to use for speculative decoding. The data must be formatted as ShareGPT, OpenAI Completions or OpenAI Chat Completions. The input can also be unencrypted captured data from a SageMaker endpoint as long as the endpoint uses one of the above formats.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelSpeculativeDecodingConfig) -> dict:
    out: dict = {}
    if "technique" in value:
        import capo_sagemaker.types.model_speculative_decoding_technique

        out["Technique"] = (
            capo_sagemaker.types.model_speculative_decoding_technique._serialize_aws_json_1_1(
                value["technique"]
            )
        )
    if "training_data_source" in value:
        import capo_sagemaker.types.model_speculative_decoding_training_data_source

        out["TrainingDataSource"] = (
            capo_sagemaker.types.model_speculative_decoding_training_data_source._serialize_aws_json_1_1(
                value["training_data_source"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelSpeculativeDecodingConfig:
    out: ModelSpeculativeDecodingConfig = {}  # type: ignore[typeddict-item]
    if data.get("Technique") is not None:
        import capo_sagemaker.types.model_speculative_decoding_technique

        out["technique"] = (
            capo_sagemaker.types.model_speculative_decoding_technique._deserialize_aws_json_1_1(
                data["Technique"]
            )
        )
    if data.get("TrainingDataSource") is not None:
        import capo_sagemaker.types.model_speculative_decoding_training_data_source

        out["training_data_source"] = (
            capo_sagemaker.types.model_speculative_decoding_training_data_source._deserialize_aws_json_1_1(
                data["TrainingDataSource"]
            )
        )
    return out

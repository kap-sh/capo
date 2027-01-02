"""Generated from Smithy shape ``com.amazonaws.cleanrooms#MLPaymentConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.model_inference_payment_config
    import capo_cleanrooms.types.model_training_payment_config
    import capo_cleanrooms.types.synthetic_data_generation_payment_config


class MLPaymentConfig(TypedDict, closed=True):
    model_training: NotRequired[
        "capo_cleanrooms.types.model_training_payment_config.ModelTrainingPaymentConfig"
    ]
    """<p>The payment responsibilities accepted by the member for model training.</p>"""
    model_inference: NotRequired[
        "capo_cleanrooms.types.model_inference_payment_config.ModelInferencePaymentConfig"
    ]
    """<p>The payment responsibilities accepted by the member for model inference.</p>"""
    synthetic_data_generation: NotRequired[
        "capo_cleanrooms.types.synthetic_data_generation_payment_config.SyntheticDataGenerationPaymentConfig"
    ]
    """<p>The payment configuration for machine learning synthetic data generation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MLPaymentConfig) -> dict:
    out: dict = {}
    if "model_training" in value:
        import capo_cleanrooms.types.model_training_payment_config

        out["modelTraining"] = (
            capo_cleanrooms.types.model_training_payment_config._serialize_json(
                value["model_training"]
            )
        )
    if "model_inference" in value:
        import capo_cleanrooms.types.model_inference_payment_config

        out["modelInference"] = (
            capo_cleanrooms.types.model_inference_payment_config._serialize_json(
                value["model_inference"]
            )
        )
    if "synthetic_data_generation" in value:
        import capo_cleanrooms.types.synthetic_data_generation_payment_config

        out["syntheticDataGeneration"] = (
            capo_cleanrooms.types.synthetic_data_generation_payment_config._serialize_json(
                value["synthetic_data_generation"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MLPaymentConfig:
    out: MLPaymentConfig = {}  # type: ignore[typeddict-item]
    if data.get("modelTraining") is not None:
        import capo_cleanrooms.types.model_training_payment_config

        out["model_training"] = (
            capo_cleanrooms.types.model_training_payment_config._deserialize_json(
                data["modelTraining"]
            )
        )
    if data.get("modelInference") is not None:
        import capo_cleanrooms.types.model_inference_payment_config

        out["model_inference"] = (
            capo_cleanrooms.types.model_inference_payment_config._deserialize_json(
                data["modelInference"]
            )
        )
    if data.get("syntheticDataGeneration") is not None:
        import capo_cleanrooms.types.synthetic_data_generation_payment_config

        out["synthetic_data_generation"] = (
            capo_cleanrooms.types.synthetic_data_generation_payment_config._deserialize_json(
                data["syntheticDataGeneration"]
            )
        )
    return out

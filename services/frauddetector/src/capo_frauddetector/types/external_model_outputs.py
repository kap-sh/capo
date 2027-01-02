"""Generated from Smithy shape ``com.amazonaws.frauddetector#ExternalModelOutputs``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.external_model_prediction_map
    import capo_frauddetector.types.external_model_summary


class ExternalModelOutputs(TypedDict, closed=True):
    external_model: NotRequired[
        "capo_frauddetector.types.external_model_summary.ExternalModelSummary"
    ]
    """<p>The Amazon SageMaker model.</p>"""
    outputs: NotRequired[
        "capo_frauddetector.types.external_model_prediction_map.ExternalModelPredictionMap"
    ]
    """<p>The fraud prediction scores from Amazon SageMaker model.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExternalModelOutputs:
    out: ExternalModelOutputs = {}  # type: ignore[typeddict-item]
    if data.get("externalModel") is not None:
        import capo_frauddetector.types.external_model_summary

        out["external_model"] = (
            capo_frauddetector.types.external_model_summary._deserialize_aws_json_1_1(
                data["externalModel"]
            )
        )
    if data.get("outputs") is not None:
        import capo_frauddetector.types.external_model_prediction_map

        out["outputs"] = (
            capo_frauddetector.types.external_model_prediction_map._deserialize_aws_json_1_1(
                data["outputs"]
            )
        )
    return out

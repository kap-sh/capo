"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SageMakerAlgorithmRecommendation``."""

from typing_extensions import NotRequired, TypedDict


class SageMakerAlgorithmRecommendation(TypedDict, closed=True):
    recommended_batch_transform_instance_type: "str"
    """<p>The instance type that the seller recommends for batch transform jobs with this algorithm.</p>"""
    recommended_realtime_inference_instance_type: NotRequired["str"]
    """<p>The instance type that the seller recommends for real-time inference endpoints with this algorithm.</p>"""
    recommended_training_instance_type: "str"
    """<p>The recommended instance type for training.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SageMakerAlgorithmRecommendation:
    out: SageMakerAlgorithmRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("recommendedBatchTransformInstanceType") is not None:
        out["recommended_batch_transform_instance_type"] = data[
            "recommendedBatchTransformInstanceType"
        ]
    else:
        out["recommended_batch_transform_instance_type"] = ""
    if data.get("recommendedRealtimeInferenceInstanceType") is not None:
        out["recommended_realtime_inference_instance_type"] = data[
            "recommendedRealtimeInferenceInstanceType"
        ]
    if data.get("recommendedTrainingInstanceType") is not None:
        out["recommended_training_instance_type"] = data[
            "recommendedTrainingInstanceType"
        ]
    else:
        out["recommended_training_instance_type"] = ""
    return out

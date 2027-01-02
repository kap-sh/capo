"""Generated from Smithy shape ``com.amazonaws.sagemaker#RealTimeInferenceRecommendation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.environment_map
    import capo_sagemaker.types.production_variant_instance_type
    import capo_sagemaker.types.string


class RealTimeInferenceRecommendation(TypedDict, closed=True):
    recommendation_id: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The recommendation ID which uniquely identifies each recommendation.</p>"""
    instance_type: NotRequired[
        "capo_sagemaker.types.production_variant_instance_type.ProductionVariantInstanceType"
    ]
    """<p>The recommended instance type for Real-Time Inference.</p>"""
    environment: NotRequired["capo_sagemaker.types.environment_map.EnvironmentMap"]
    """<p>The recommended environment variables to set in the model container for Real-Time Inference.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RealTimeInferenceRecommendation:
    out: RealTimeInferenceRecommendation = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.production_variant_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.production_variant_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("Environment") is not None:
        import capo_sagemaker.types.environment_map

        out["environment"] = (
            capo_sagemaker.types.environment_map._deserialize_aws_json_1_1(
                data["Environment"]
            )
        )
    return out

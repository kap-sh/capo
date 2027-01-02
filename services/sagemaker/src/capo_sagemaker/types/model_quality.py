"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelQuality``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.metrics_source


class ModelQuality(TypedDict, closed=True):
    statistics: NotRequired["capo_sagemaker.types.metrics_source.MetricsSource"]
    """<p>Model quality statistics.</p>"""
    constraints: NotRequired["capo_sagemaker.types.metrics_source.MetricsSource"]
    """<p>Model quality constraints.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelQuality) -> dict:
    out: dict = {}
    if "statistics" in value:
        import capo_sagemaker.types.metrics_source

        out["Statistics"] = capo_sagemaker.types.metrics_source._serialize_aws_json_1_1(
            value["statistics"]
        )
    if "constraints" in value:
        import capo_sagemaker.types.metrics_source

        out["Constraints"] = (
            capo_sagemaker.types.metrics_source._serialize_aws_json_1_1(
                value["constraints"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelQuality:
    out: ModelQuality = {}  # type: ignore[typeddict-item]
    if data.get("Statistics") is not None:
        import capo_sagemaker.types.metrics_source

        out["statistics"] = (
            capo_sagemaker.types.metrics_source._deserialize_aws_json_1_1(
                data["Statistics"]
            )
        )
    if data.get("Constraints") is not None:
        import capo_sagemaker.types.metrics_source

        out["constraints"] = (
            capo_sagemaker.types.metrics_source._deserialize_aws_json_1_1(
                data["Constraints"]
            )
        )
    return out

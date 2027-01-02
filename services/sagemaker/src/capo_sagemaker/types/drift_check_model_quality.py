"""Generated from Smithy shape ``com.amazonaws.sagemaker#DriftCheckModelQuality``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.metrics_source


class DriftCheckModelQuality(TypedDict, closed=True):
    statistics: NotRequired["capo_sagemaker.types.metrics_source.MetricsSource"]
    """<p>The drift check model quality statistics.</p>"""
    constraints: NotRequired["capo_sagemaker.types.metrics_source.MetricsSource"]
    """<p>The drift check model quality constraints.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DriftCheckModelQuality) -> dict:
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


def _deserialize_aws_json_1_1(data: dict) -> DriftCheckModelQuality:
    out: DriftCheckModelQuality = {}  # type: ignore[typeddict-item]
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

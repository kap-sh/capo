"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_version
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.timestamp


class EdgeModel(TypedDict, closed=True):
    model_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the model.</p>"""
    model_version: NotRequired["capo_sagemaker.types.edge_version.EdgeVersion"]
    """<p>The model version.</p>"""
    latest_sample_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp of the last data sample taken.</p>"""
    latest_inference: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp of the last inference that was made.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EdgeModel:
    out: EdgeModel = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelVersion") is not None:
        out["model_version"] = data["ModelVersion"]
    if data.get("LatestSampleTime") is not None:
        import capo_sagemaker.types.timestamp

        out["latest_sample_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LatestSampleTime"]
            )
        )
    if data.get("LatestInference") is not None:
        import capo_sagemaker.types.timestamp

        out["latest_inference"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LatestInference"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.integer


class InferenceMetrics(TypedDict, closed=True):
    max_invocations: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The expected maximum number of requests per minute for the instance.</p>"""
    model_latency: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The expected model latency at maximum invocations per minute for the instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceMetrics:
    out: InferenceMetrics = {}  # type: ignore[typeddict-item]
    if data.get("MaxInvocations") is not None:
        out["max_invocations"] = data["MaxInvocations"]
    if data.get("ModelLatency") is not None:
        out["model_latency"] = data["ModelLatency"]
    return out

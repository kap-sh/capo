"""Generated from Smithy shape ``com.amazonaws.sagemaker#RecommendationMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.float
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.model_setup_time
    import capo_sagemaker.types.utilization_metric


class RecommendationMetrics(TypedDict, closed=True):
    cost_per_hour: NotRequired["capo_sagemaker.types.float.Float"]
    """<p>Defines the cost per hour for the instance. </p>"""
    cost_per_inference: NotRequired["capo_sagemaker.types.float.Float"]
    """<p>Defines the cost per inference for the instance .</p>"""
    max_invocations: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The expected maximum number of requests per minute for the instance.</p>"""
    model_latency: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The expected model latency at maximum invocation per minute for the instance.</p>"""
    cpu_utilization: NotRequired[
        "capo_sagemaker.types.utilization_metric.UtilizationMetric"
    ]
    """<p>The expected CPU utilization at maximum invocations per minute for the instance.</p> <p> <code>NaN</code> indicates that the value is not available.</p>"""
    memory_utilization: NotRequired[
        "capo_sagemaker.types.utilization_metric.UtilizationMetric"
    ]
    """<p>The expected memory utilization at maximum invocations per minute for the instance.</p> <p> <code>NaN</code> indicates that the value is not available.</p>"""
    model_setup_time: NotRequired[
        "capo_sagemaker.types.model_setup_time.ModelSetupTime"
    ]
    """<p>The time it takes to launch new compute resources for a serverless endpoint. The time can vary depending on the model size, how long it takes to download the model, and the start-up time of the container.</p> <p> <code>NaN</code> indicates that the value is not available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RecommendationMetrics:
    out: RecommendationMetrics = {}  # type: ignore[typeddict-item]
    if data.get("CostPerHour") is not None:
        out["cost_per_hour"] = float(data["CostPerHour"])
    if data.get("CostPerInference") is not None:
        out["cost_per_inference"] = float(data["CostPerInference"])
    if data.get("MaxInvocations") is not None:
        out["max_invocations"] = data["MaxInvocations"]
    if data.get("ModelLatency") is not None:
        out["model_latency"] = data["ModelLatency"]
    if data.get("CpuUtilization") is not None:
        out["cpu_utilization"] = float(data["CpuUtilization"])
    if data.get("MemoryUtilization") is not None:
        out["memory_utilization"] = float(data["MemoryUtilization"])
    if data.get("ModelSetupTime") is not None:
        out["model_setup_time"] = data["ModelSetupTime"]
    return out

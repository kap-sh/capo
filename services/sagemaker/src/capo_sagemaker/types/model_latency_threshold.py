"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelLatencyThreshold``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.string64


class ModelLatencyThreshold(TypedDict, closed=True):
    percentile: NotRequired["capo_sagemaker.types.string64.String64"]
    """<p>The model latency percentile threshold. Acceptable values are <code>P95</code> and <code>P99</code>. For custom load tests, specify the value as <code>P95</code>.</p>"""
    value_in_milliseconds: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The model latency percentile value in milliseconds.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelLatencyThreshold) -> dict:
    out: dict = {}
    if "percentile" in value:
        out["Percentile"] = value["percentile"]
    if "value_in_milliseconds" in value:
        out["ValueInMilliseconds"] = value["value_in_milliseconds"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelLatencyThreshold:
    out: ModelLatencyThreshold = {}  # type: ignore[typeddict-item]
    if data.get("Percentile") is not None:
        out["percentile"] = data["Percentile"]
    if data.get("ValueInMilliseconds") is not None:
        out["value_in_milliseconds"] = data["ValueInMilliseconds"]
    return out

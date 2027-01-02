"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorSampling``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_sampling_max_records
    import capo_sagemaker.types.model_monitor_sampling_percentage


class ModelMonitorSampling(TypedDict, closed=True):
    sampling_percentage: NotRequired[
        "capo_sagemaker.types.model_monitor_sampling_percentage.ModelMonitorSamplingPercentage"
    ]
    """<p>The percentage of traces to sample. Valid values are from 0.01 to 100.</p>"""
    max_records: NotRequired[
        "capo_sagemaker.types.model_monitor_sampling_max_records.ModelMonitorSamplingMaxRecords"
    ]
    """<p>The maximum number of records to sample. Valid values are from 1 to 5000.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelMonitorSampling) -> dict:
    out: dict = {}
    if "sampling_percentage" in value:
        out["SamplingPercentage"] = (
            "NaN"
            if value["sampling_percentage"] != value["sampling_percentage"]
            else "Infinity"
            if value["sampling_percentage"] == float("inf")
            else "-Infinity"
            if value["sampling_percentage"] == float("-inf")
            else value["sampling_percentage"]
        )
    if "max_records" in value:
        out["MaxRecords"] = value["max_records"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelMonitorSampling:
    out: ModelMonitorSampling = {}  # type: ignore[typeddict-item]
    if data.get("SamplingPercentage") is not None:
        out["sampling_percentage"] = float(data["SamplingPercentage"])
    if data.get("MaxRecords") is not None:
        out["max_records"] = data["MaxRecords"]
    return out

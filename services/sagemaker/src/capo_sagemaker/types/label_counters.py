"""Generated from Smithy shape ``com.amazonaws.sagemaker#LabelCounters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.label_counter


class LabelCounters(TypedDict, closed=True):
    total_labeled: NotRequired["capo_sagemaker.types.label_counter.LabelCounter"]
    """<p>The total number of objects labeled.</p>"""
    human_labeled: NotRequired["capo_sagemaker.types.label_counter.LabelCounter"]
    """<p>The total number of objects labeled by a human worker.</p>"""
    machine_labeled: NotRequired["capo_sagemaker.types.label_counter.LabelCounter"]
    """<p>The total number of objects labeled by automated data labeling.</p>"""
    failed_non_retryable_error: NotRequired[
        "capo_sagemaker.types.label_counter.LabelCounter"
    ]
    """<p>The total number of objects that could not be labeled due to an error.</p>"""
    unlabeled: NotRequired["capo_sagemaker.types.label_counter.LabelCounter"]
    """<p>The total number of objects not yet labeled.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LabelCounters:
    out: LabelCounters = {}  # type: ignore[typeddict-item]
    if data.get("TotalLabeled") is not None:
        out["total_labeled"] = data["TotalLabeled"]
    if data.get("HumanLabeled") is not None:
        out["human_labeled"] = data["HumanLabeled"]
    if data.get("MachineLabeled") is not None:
        out["machine_labeled"] = data["MachineLabeled"]
    if data.get("FailedNonRetryableError") is not None:
        out["failed_non_retryable_error"] = data["FailedNonRetryableError"]
    if data.get("Unlabeled") is not None:
        out["unlabeled"] = data["Unlabeled"]
    return out

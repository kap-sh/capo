"""Generated from Smithy shape ``com.amazonaws.sagemaker#LabelCountersForWorkteam``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.label_counter


class LabelCountersForWorkteam(TypedDict, closed=True):
    human_labeled: NotRequired["capo_sagemaker.types.label_counter.LabelCounter"]
    """<p>The total number of data objects labeled by a human worker.</p>"""
    pending_human: NotRequired["capo_sagemaker.types.label_counter.LabelCounter"]
    """<p>The total number of data objects that need to be labeled by a human worker.</p>"""
    total: NotRequired["capo_sagemaker.types.label_counter.LabelCounter"]
    """<p>The total number of tasks in the labeling job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LabelCountersForWorkteam:
    out: LabelCountersForWorkteam = {}  # type: ignore[typeddict-item]
    if data.get("HumanLabeled") is not None:
        out["human_labeled"] = data["HumanLabeled"]
    if data.get("PendingHuman") is not None:
        out["pending_human"] = data["PendingHuman"]
    if data.get("Total") is not None:
        out["total"] = data["Total"]
    return out

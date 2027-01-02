"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrialComponentSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.source_type
    import capo_sagemaker.types.trial_component_source_arn


class TrialComponentSource(TypedDict, closed=True):
    source_arn: NotRequired[
        "capo_sagemaker.types.trial_component_source_arn.TrialComponentSourceArn"
    ]
    """<p>The source Amazon Resource Name (ARN).</p>"""
    source_type: NotRequired["capo_sagemaker.types.source_type.SourceType"]
    """<p>The source job type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrialComponentSource:
    out: TrialComponentSource = {}  # type: ignore[typeddict-item]
    if data.get("SourceArn") is not None:
        out["source_arn"] = data["SourceArn"]
    if data.get("SourceType") is not None:
        out["source_type"] = data["SourceType"]
    return out

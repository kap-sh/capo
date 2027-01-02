"""Generated from Smithy shape ``com.amazonaws.sagemaker#ExperimentSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.experiment_source_arn
    import capo_sagemaker.types.source_type


class ExperimentSource(TypedDict, closed=True):
    source_arn: NotRequired[
        "capo_sagemaker.types.experiment_source_arn.ExperimentSourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the source.</p>"""
    source_type: NotRequired["capo_sagemaker.types.source_type.SourceType"]
    """<p>The source type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExperimentSource:
    out: ExperimentSource = {}  # type: ignore[typeddict-item]
    if data.get("SourceArn") is not None:
        out["source_arn"] = data["SourceArn"]
    if data.get("SourceType") is not None:
        out["source_type"] = data["SourceType"]
    return out

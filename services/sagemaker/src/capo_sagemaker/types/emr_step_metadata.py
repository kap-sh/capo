"""Generated from Smithy shape ``com.amazonaws.sagemaker#EMRStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.string1024


class EMRStepMetadata(TypedDict, closed=True):
    cluster_id: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The identifier of the EMR cluster.</p>"""
    step_id: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The identifier of the EMR cluster step.</p>"""
    step_name: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The name of the EMR cluster step.</p>"""
    log_file_path: NotRequired["capo_sagemaker.types.string1024.String1024"]
    """<p>The path to the log file where the cluster step's failure root cause is recorded.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EMRStepMetadata:
    out: EMRStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    if data.get("StepId") is not None:
        out["step_id"] = data["StepId"]
    if data.get("StepName") is not None:
        out["step_name"] = data["StepName"]
    if data.get("LogFilePath") is not None:
        out["log_file_path"] = data["LogFilePath"]
    return out

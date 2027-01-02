"""Generated from Smithy shape ``com.amazonaws.sagemaker#StopAutoMLJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_job_name


class StopAutoMLJobRequest(TypedDict, closed=True):
    auto_ml_job_name: NotRequired["capo_sagemaker.types.auto_ml_job_name.AutoMLJobName"]
    """<p>The name of the object you are requesting.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopAutoMLJobRequest) -> dict:
    out: dict = {}
    if "auto_ml_job_name" in value:
        out["AutoMLJobName"] = value["auto_ml_job_name"]
    return out

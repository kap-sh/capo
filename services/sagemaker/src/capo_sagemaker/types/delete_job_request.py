"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.job_category
    import capo_sagemaker.types.job_name


class DeleteJobRequest(TypedDict, closed=True):
    job_name: NotRequired["capo_sagemaker.types.job_name.JobName"]
    """<p>The name of the job to delete.</p>"""
    job_category: NotRequired["capo_sagemaker.types.job_category.JobCategory"]
    """<p>The category of the job to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteJobRequest) -> dict:
    out: dict = {}
    if "job_name" in value:
        out["JobName"] = value["job_name"]
    if "job_category" in value:
        import capo_sagemaker.types.job_category

        out["JobCategory"] = capo_sagemaker.types.job_category._serialize_aws_json_1_1(
            value["job_category"]
        )
    return out

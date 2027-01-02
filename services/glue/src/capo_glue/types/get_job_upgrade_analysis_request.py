"""Generated from Smithy shape ``com.amazonaws.glue#GetJobUpgradeAnalysisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.id
    import capo_glue.types.name


class GetJobUpgradeAnalysisRequest(TypedDict, closed=True):
    analysis_id: "capo_glue.types.id.Id"
    """<p>The unique identifier of the upgrade analysis to retrieve.</p>"""
    job_name: "capo_glue.types.name.Name"
    """<p>The name of the job associated with the analysis.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetJobUpgradeAnalysisRequest) -> dict:
    out: dict = {}
    out["analysisId"] = value["analysis_id"]
    out["jobName"] = value["job_name"]
    return out

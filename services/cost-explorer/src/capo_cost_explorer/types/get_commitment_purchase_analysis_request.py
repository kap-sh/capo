"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetCommitmentPurchaseAnalysisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.analysis_id


class GetCommitmentPurchaseAnalysisRequest(TypedDict, closed=True):
    analysis_id: "capo_cost_explorer.types.analysis_id.AnalysisId"
    """<p>The analysis ID that's associated with the commitment purchase analysis.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetCommitmentPurchaseAnalysisRequest) -> dict:
    out: dict = {}
    out["AnalysisId"] = value["analysis_id"]
    return out

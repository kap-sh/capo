"""Generated from Smithy shape ``com.amazonaws.costexplorer#AnalysisSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.analysis_id
    import capo_cost_explorer.types.analysis_status
    import capo_cost_explorer.types.commitment_purchase_analysis_configuration
    import capo_cost_explorer.types.error_code
    import capo_cost_explorer.types.zoned_date_time


class AnalysisSummary(TypedDict, closed=True):
    estimated_completion_time: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    """<p>The estimated time for when the analysis will complete.</p>"""
    analysis_completion_time: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    """<p>The completion time of the analysis.</p>"""
    analysis_started_time: NotRequired[
        "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
    ]
    """<p>The start time of the analysis.</p>"""
    analysis_status: NotRequired[
        "capo_cost_explorer.types.analysis_status.AnalysisStatus"
    ]
    """<p>The status of the analysis.</p>"""
    error_code: NotRequired["capo_cost_explorer.types.error_code.ErrorCode"]
    """<p>The error code used for the analysis.</p>"""
    analysis_id: NotRequired["capo_cost_explorer.types.analysis_id.AnalysisId"]
    """<p>The analysis ID that's associated with the commitment purchase analysis.</p>"""
    commitment_purchase_analysis_configuration: NotRequired[
        "capo_cost_explorer.types.commitment_purchase_analysis_configuration.CommitmentPurchaseAnalysisConfiguration"
    ]
    """<p>The configuration for the commitment purchase analysis.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AnalysisSummary:
    out: AnalysisSummary = {}  # type: ignore[typeddict-item]
    if data.get("EstimatedCompletionTime") is not None:
        out["estimated_completion_time"] = data["EstimatedCompletionTime"]
    if data.get("AnalysisCompletionTime") is not None:
        out["analysis_completion_time"] = data["AnalysisCompletionTime"]
    if data.get("AnalysisStartedTime") is not None:
        out["analysis_started_time"] = data["AnalysisStartedTime"]
    if data.get("AnalysisStatus") is not None:
        import capo_cost_explorer.types.analysis_status

        out["analysis_status"] = (
            capo_cost_explorer.types.analysis_status._deserialize_aws_json_1_1(
                data["AnalysisStatus"]
            )
        )
    if data.get("ErrorCode") is not None:
        import capo_cost_explorer.types.error_code

        out["error_code"] = (
            capo_cost_explorer.types.error_code._deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    if data.get("AnalysisId") is not None:
        out["analysis_id"] = data["AnalysisId"]
    if data.get("CommitmentPurchaseAnalysisConfiguration") is not None:
        import capo_cost_explorer.types.commitment_purchase_analysis_configuration

        out["commitment_purchase_analysis_configuration"] = (
            capo_cost_explorer.types.commitment_purchase_analysis_configuration._deserialize_aws_json_1_1(
                data["CommitmentPurchaseAnalysisConfiguration"]
            )
        )
    return out

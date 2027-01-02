"""Generated from Smithy shape ``com.amazonaws.costexplorer#StartCommitmentPurchaseAnalysisRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.commitment_purchase_analysis_configuration


class StartCommitmentPurchaseAnalysisRequest(TypedDict, closed=True):
    commitment_purchase_analysis_configuration: "capo_cost_explorer.types.commitment_purchase_analysis_configuration.CommitmentPurchaseAnalysisConfiguration"
    """<p>The configuration for the commitment purchase analysis.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartCommitmentPurchaseAnalysisRequest) -> dict:
    out: dict = {}
    import capo_cost_explorer.types.commitment_purchase_analysis_configuration

    out["CommitmentPurchaseAnalysisConfiguration"] = (
        capo_cost_explorer.types.commitment_purchase_analysis_configuration._serialize_aws_json_1_1(
            value["commitment_purchase_analysis_configuration"]
        )
    )
    return out

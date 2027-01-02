"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansAmortizedCommitment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class SavingsPlansAmortizedCommitment(TypedDict, closed=True):
    amortized_recurring_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The amortized amount of your Savings Plans commitment that was purchased with either a <code>Partial</code> or a <code>NoUpfront</code>.</p>"""
    amortized_upfront_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The amortized amount of your Savings Plans commitment that was purchased with an <code>Upfront</code> or <code>PartialUpfront</code> Savings Plans.</p>"""
    total_amortized_commitment: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The total amortized amount of your Savings Plans commitment, regardless of your Savings Plans purchase method. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansAmortizedCommitment:
    out: SavingsPlansAmortizedCommitment = {}  # type: ignore[typeddict-item]
    if data.get("AmortizedRecurringCommitment") is not None:
        out["amortized_recurring_commitment"] = data["AmortizedRecurringCommitment"]
    if data.get("AmortizedUpfrontCommitment") is not None:
        out["amortized_upfront_commitment"] = data["AmortizedUpfrontCommitment"]
    if data.get("TotalAmortizedCommitment") is not None:
        out["total_amortized_commitment"] = data["TotalAmortizedCommitment"]
    return out

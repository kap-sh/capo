"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ComputeSavingsPlansConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class ComputeSavingsPlansConfiguration(TypedDict, closed=True):
    account_scope: NotRequired["str"]
    """<p>The account scope for which you want recommendations. Amazon Web Services calculates recommendations including the management account and member accounts if the value is set to <code>PAYER</code>. If the value is <code>LINKED</code>, recommendations are calculated for individual member accounts only.</p>"""
    term: NotRequired["str"]
    """<p>The Savings Plans recommendation term in years.</p>"""
    payment_option: NotRequired["str"]
    """<p>The payment option for the commitment.</p>"""
    hourly_commitment: NotRequired["str"]
    """<p>The hourly commitment for the Savings Plans type.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ComputeSavingsPlansConfiguration:
    out: ComputeSavingsPlansConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("accountScope") is not None:
        out["account_scope"] = data["accountScope"]
    if data.get("term") is not None:
        out["term"] = data["term"]
    if data.get("paymentOption") is not None:
        out["payment_option"] = data["paymentOption"]
    if data.get("hourlyCommitment") is not None:
        out["hourly_commitment"] = data["hourlyCommitment"]
    return out

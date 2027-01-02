"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#Ec2InstanceSavingsPlansConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class Ec2InstanceSavingsPlansConfiguration(TypedDict, closed=True):
    account_scope: NotRequired["str"]
    """<p>The account scope for which you want recommendations.</p>"""
    term: NotRequired["str"]
    """<p>The Savings Plans recommendation term in years.</p>"""
    payment_option: NotRequired["str"]
    """<p>The payment option for the commitment.</p>"""
    hourly_commitment: NotRequired["str"]
    """<p>The hourly commitment for the Savings Plans type.</p>"""
    instance_family: NotRequired["str"]
    """<p>The instance family of the recommended Savings Plans.</p>"""
    savings_plans_region: NotRequired["str"]
    """<p>The Amazon Web Services Region of the commitment.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Ec2InstanceSavingsPlansConfiguration:
    out: Ec2InstanceSavingsPlansConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("accountScope") is not None:
        out["account_scope"] = data["accountScope"]
    if data.get("term") is not None:
        out["term"] = data["term"]
    if data.get("paymentOption") is not None:
        out["payment_option"] = data["paymentOption"]
    if data.get("hourlyCommitment") is not None:
        out["hourly_commitment"] = data["hourlyCommitment"]
    if data.get("instanceFamily") is not None:
        out["instance_family"] = data["instanceFamily"]
    if data.get("savingsPlansRegion") is not None:
        out["savings_plans_region"] = data["savingsPlansRegion"]
    return out

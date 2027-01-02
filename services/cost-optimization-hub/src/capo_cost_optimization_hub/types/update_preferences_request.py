"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#UpdatePreferencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.member_account_discount_visibility
    import capo_cost_optimization_hub.types.preferred_commitment
    import capo_cost_optimization_hub.types.savings_estimation_mode


class UpdatePreferencesRequest(TypedDict, closed=True):
    savings_estimation_mode: NotRequired[
        "capo_cost_optimization_hub.types.savings_estimation_mode.SavingsEstimationMode"
    ]
    """<p>Sets the "savings estimation mode" preference.</p>"""
    member_account_discount_visibility: NotRequired[
        "capo_cost_optimization_hub.types.member_account_discount_visibility.MemberAccountDiscountVisibility"
    ]
    """<p>Sets the "member account discount visibility" preference.</p>"""
    preferred_commitment: NotRequired[
        "capo_cost_optimization_hub.types.preferred_commitment.PreferredCommitment"
    ]
    """<p>Sets the preferences for how Reserved Instances and Savings Plans cost-saving opportunities are prioritized in terms of payment option and term length.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdatePreferencesRequest) -> dict:
    out: dict = {}
    if "savings_estimation_mode" in value:
        import capo_cost_optimization_hub.types.savings_estimation_mode

        out["savingsEstimationMode"] = (
            capo_cost_optimization_hub.types.savings_estimation_mode._serialize_aws_json_1_0(
                value["savings_estimation_mode"]
            )
        )
    if "member_account_discount_visibility" in value:
        import capo_cost_optimization_hub.types.member_account_discount_visibility

        out["memberAccountDiscountVisibility"] = (
            capo_cost_optimization_hub.types.member_account_discount_visibility._serialize_aws_json_1_0(
                value["member_account_discount_visibility"]
            )
        )
    if "preferred_commitment" in value:
        import capo_cost_optimization_hub.types.preferred_commitment

        out["preferredCommitment"] = (
            capo_cost_optimization_hub.types.preferred_commitment._serialize_aws_json_1_0(
                value["preferred_commitment"]
            )
        )
    return out

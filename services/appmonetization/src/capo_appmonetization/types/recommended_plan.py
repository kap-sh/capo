"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendedPlan``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.billing_cycle
    import capo_appmonetization.types.price
    import capo_appmonetization.types.recommended_plan_code
    import capo_appmonetization.types.recommended_plan_code_list
    import capo_appmonetization.types.recommended_plan_name
    import capo_appmonetization.types.recommended_quota_list


class RecommendedPlan(TypedDict, closed=True):
    plan_code: "capo_appmonetization.types.recommended_plan_code.RecommendedPlanCode"
    """This plan's key within the recommendation, for example `pro`. The request's `planOptions.planPrices`, and this plan's `upgradePlanCodes` and `downgradePlanCodes`, refer to plans by it. It is not a PlanId: CreatePlan assigns the PlanId when the plan is created."""
    name: "capo_appmonetization.types.recommended_plan_name.RecommendedPlanName"
    """Plan name shown to buyers, for example `Pro` or `Annual`."""
    billing_cycle: "capo_appmonetization.types.billing_cycle.BillingCycle"
    """How often the plan bills, as in CreatePlan's `definition.billingCycle`."""
    price: "capo_appmonetization.types.price.Price"
    """Subscription price per billing cycle."""
    included_quotas: (
        "capo_appmonetization.types.recommended_quota_list.RecommendedQuotaList"
    )
    """Units included per action, with what happens past them."""
    upgrade_plan_codes: (
        "capo_appmonetization.types.recommended_plan_code_list.RecommendedPlanCodeList"
    )
    """Plan codes a subscriber can upgrade to, cheapest first."""
    downgrade_plan_codes: (
        "capo_appmonetization.types.recommended_plan_code_list.RecommendedPlanCodeList"
    )
    """Plan codes a subscriber can downgrade to, cheapest first."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendedPlan:
    out: RecommendedPlan = {}  # type: ignore[typeddict-item]
    if data.get("planCode") is not None:
        out["plan_code"] = data["planCode"]
    else:
        out["plan_code"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("billingCycle") is not None:
        import capo_appmonetization.types.billing_cycle

        out["billing_cycle"] = (
            capo_appmonetization.types.billing_cycle._deserialize_json(
                data["billingCycle"]
            )
        )
    else:
        import typing

        out["billing_cycle"] = typing.cast(
            "capo_appmonetization.types.billing_cycle.BillingCycle", ""
        )
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price._deserialize_json(data["price"])
    else:
        raise DeserializationError("RecommendedPlan.price required")
    if data.get("includedQuotas") is not None:
        import capo_appmonetization.types.recommended_quota_list

        out["included_quotas"] = (
            capo_appmonetization.types.recommended_quota_list._deserialize_json(
                data["includedQuotas"]
            )
        )
    else:
        out["included_quotas"] = []
    if data.get("upgradePlanCodes") is not None:
        import capo_appmonetization.types.recommended_plan_code_list

        out["upgrade_plan_codes"] = (
            capo_appmonetization.types.recommended_plan_code_list._deserialize_json(
                data["upgradePlanCodes"]
            )
        )
    else:
        out["upgrade_plan_codes"] = []
    if data.get("downgradePlanCodes") is not None:
        import capo_appmonetization.types.recommended_plan_code_list

        out["downgrade_plan_codes"] = (
            capo_appmonetization.types.recommended_plan_code_list._deserialize_json(
                data["downgradePlanCodes"]
            )
        )
    else:
        out["downgrade_plan_codes"] = []
    return out

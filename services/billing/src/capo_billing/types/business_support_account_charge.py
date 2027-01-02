"""Generated from Smithy shape ``com.amazonaws.billing#BusinessSupportAccountCharge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billing.types.account_id
    import capo_billing.types.business_support_discount
    import capo_billing.types.business_support_service_spend_list
    import capo_billing.types.business_support_tier_charge_list


class BusinessSupportAccountCharge(TypedDict, closed=True):
    account_id: "capo_billing.types.account_id.AccountId"
    """<p>The linked account ID.</p>"""
    support_plan_name: "str"
    """<p>The Support plan name for this account. Valid values: <code>AWSSupportBusiness</code> (Business Support plan), <code>AWSSupportDeveloper</code> (Developer Support plan), <code>AWSSupportEssential</code> (Basic Support plan).</p>"""
    total_charge: "str"
    """<p>The total Business Support charge amount for this account in the billing month.</p>"""
    total_usage_basis: "str"
    """<p>The total Support-eligible spend used as the basis for calculating the Business Support charge for this account.</p>"""
    tier_charges: NotRequired[
        "capo_billing.types.business_support_tier_charge_list.BusinessSupportTierChargeList"
    ]
    """<p>The tier-level charges that make up the total Business Support charge for this account. Each tier represents a spend range with its own rate.</p>"""
    support_discount: NotRequired[
        "capo_billing.types.business_support_discount.BusinessSupportDiscount"
    ]
    """<p>The discount applied to the Business Support charge for this account, if any. This field is absent when no discount applies.</p>"""
    support_eligible_spend_by_service: NotRequired[
        "capo_billing.types.business_support_service_spend_list.BusinessSupportServiceSpendList"
    ]
    """<p>The Support-eligible spend broken down by contributing service for this account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BusinessSupportAccountCharge:
    out: BusinessSupportAccountCharge = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("supportPlanName") is not None:
        out["support_plan_name"] = data["supportPlanName"]
    else:
        out["support_plan_name"] = ""
    if data.get("totalCharge") is not None:
        out["total_charge"] = data["totalCharge"]
    else:
        out["total_charge"] = ""
    if data.get("totalUsageBasis") is not None:
        out["total_usage_basis"] = data["totalUsageBasis"]
    else:
        out["total_usage_basis"] = ""
    if data.get("tierCharges") is not None:
        import capo_billing.types.business_support_tier_charge_list

        out["tier_charges"] = (
            capo_billing.types.business_support_tier_charge_list._deserialize_aws_json_1_0(
                data["tierCharges"]
            )
        )
    if data.get("supportDiscount") is not None:
        import capo_billing.types.business_support_discount

        out["support_discount"] = (
            capo_billing.types.business_support_discount._deserialize_aws_json_1_0(
                data["supportDiscount"]
            )
        )
    if data.get("supportEligibleSpendByService") is not None:
        import capo_billing.types.business_support_service_spend_list

        out["support_eligible_spend_by_service"] = (
            capo_billing.types.business_support_service_spend_list._deserialize_aws_json_1_0(
                data["supportEligibleSpendByService"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BillEstimateLineItemSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.account_id
    import capo_bcm_pricing_calculator.types.availability_zone
    import capo_bcm_pricing_calculator.types.cost_amount
    import capo_bcm_pricing_calculator.types.operation
    import capo_bcm_pricing_calculator.types.resource_id
    import capo_bcm_pricing_calculator.types.savings_plan_arns
    import capo_bcm_pricing_calculator.types.service_code
    import capo_bcm_pricing_calculator.types.usage_quantity_result
    import capo_bcm_pricing_calculator.types.usage_type


class BillEstimateLineItemSummary(TypedDict, closed=True):
    service_code: "capo_bcm_pricing_calculator.types.service_code.ServiceCode"
    """<p> The Amazon Web Services service code associated with this line item. </p>"""
    usage_type: "capo_bcm_pricing_calculator.types.usage_type.UsageType"
    """<p> The type of usage for this line item. </p>"""
    operation: "capo_bcm_pricing_calculator.types.operation.Operation"
    """<p> The specific operation associated with this line item. </p>"""
    location: NotRequired["str"]
    """<p> The location associated with this line item. </p>"""
    availability_zone: NotRequired[
        "capo_bcm_pricing_calculator.types.availability_zone.AvailabilityZone"
    ]
    """<p> The availability zone associated with this line item, if applicable. </p>"""
    id: NotRequired["capo_bcm_pricing_calculator.types.resource_id.ResourceId"]
    """<p> The unique identifier of this line item. </p>"""
    line_item_id: NotRequired["str"]
    """<p> The line item identifier from the original bill. </p>"""
    line_item_type: NotRequired["str"]
    """<p> The type of this line item (e.g., Usage, Tax, Credit). </p>"""
    payer_account_id: NotRequired[
        "capo_bcm_pricing_calculator.types.account_id.AccountId"
    ]
    """<p> The Amazon Web Services account ID of the payer for this line item. </p>"""
    usage_account_id: NotRequired[
        "capo_bcm_pricing_calculator.types.account_id.AccountId"
    ]
    """<p> The Amazon Web Services account ID associated with the usage for this line item. </p>"""
    estimated_usage_quantity: NotRequired[
        "capo_bcm_pricing_calculator.types.usage_quantity_result.UsageQuantityResult"
    ]
    """<p> The estimated usage quantity for this line item. </p>"""
    estimated_cost: NotRequired[
        "capo_bcm_pricing_calculator.types.cost_amount.CostAmount"
    ]
    """<p> The estimated cost for this line item. </p>"""
    historical_usage_quantity: NotRequired[
        "capo_bcm_pricing_calculator.types.usage_quantity_result.UsageQuantityResult"
    ]
    """<p> The historical usage quantity for this line item. </p>"""
    historical_cost: NotRequired[
        "capo_bcm_pricing_calculator.types.cost_amount.CostAmount"
    ]
    """<p> The historical cost for this line item. </p>"""
    savings_plan_arns: NotRequired[
        "capo_bcm_pricing_calculator.types.savings_plan_arns.SavingsPlanArns"
    ]
    """<p> The Amazon Resource Names (ARNs) of any Savings Plans applied to this line item. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BillEstimateLineItemSummary:
    out: BillEstimateLineItemSummary = {}  # type: ignore[typeddict-item]
    if data.get("serviceCode") is not None:
        out["service_code"] = data["serviceCode"]
    else:
        out["service_code"] = ""
    if data.get("usageType") is not None:
        out["usage_type"] = data["usageType"]
    else:
        out["usage_type"] = ""
    if data.get("operation") is not None:
        out["operation"] = data["operation"]
    else:
        out["operation"] = ""
    if data.get("location") is not None:
        out["location"] = data["location"]
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("lineItemId") is not None:
        out["line_item_id"] = data["lineItemId"]
    if data.get("lineItemType") is not None:
        out["line_item_type"] = data["lineItemType"]
    if data.get("payerAccountId") is not None:
        out["payer_account_id"] = data["payerAccountId"]
    if data.get("usageAccountId") is not None:
        out["usage_account_id"] = data["usageAccountId"]
    if data.get("estimatedUsageQuantity") is not None:
        import capo_bcm_pricing_calculator.types.usage_quantity_result

        out["estimated_usage_quantity"] = (
            capo_bcm_pricing_calculator.types.usage_quantity_result._deserialize_aws_json_1_0(
                data["estimatedUsageQuantity"]
            )
        )
    if data.get("estimatedCost") is not None:
        import capo_bcm_pricing_calculator.types.cost_amount

        out["estimated_cost"] = (
            capo_bcm_pricing_calculator.types.cost_amount._deserialize_aws_json_1_0(
                data["estimatedCost"]
            )
        )
    if data.get("historicalUsageQuantity") is not None:
        import capo_bcm_pricing_calculator.types.usage_quantity_result

        out["historical_usage_quantity"] = (
            capo_bcm_pricing_calculator.types.usage_quantity_result._deserialize_aws_json_1_0(
                data["historicalUsageQuantity"]
            )
        )
    if data.get("historicalCost") is not None:
        import capo_bcm_pricing_calculator.types.cost_amount

        out["historical_cost"] = (
            capo_bcm_pricing_calculator.types.cost_amount._deserialize_aws_json_1_0(
                data["historicalCost"]
            )
        )
    if data.get("savingsPlanArns") is not None:
        import capo_bcm_pricing_calculator.types.savings_plan_arns

        out["savings_plan_arns"] = (
            capo_bcm_pricing_calculator.types.savings_plan_arns._deserialize_aws_json_1_0(
                data["savingsPlanArns"]
            )
        )
    return out

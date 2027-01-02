"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_amount
    import capo_bcm_pricing_calculator.types.key
    import capo_bcm_pricing_calculator.types.operation
    import capo_bcm_pricing_calculator.types.service_code
    import capo_bcm_pricing_calculator.types.usage_type


class GetUsageLinesEstimatedCostInput(TypedDict, closed=True):
    service_code: "capo_bcm_pricing_calculator.types.service_code.ServiceCode"
    """<p> The Amazon Web Services service code of the usage line, for example <code>AmazonEC2</code>. </p>"""
    usage_type: "capo_bcm_pricing_calculator.types.usage_type.UsageType"
    """<p> The usage type of the usage line, for example <code>BoxUsage:t3.micro</code>. </p>"""
    operation: "capo_bcm_pricing_calculator.types.operation.Operation"
    """<p> The operation of the usage line, for example <code>RunInstances</code>. </p>"""
    key: "capo_bcm_pricing_calculator.types.key.Key"
    """<p> A unique identifier for the usage line in the request. Use the key to match the usage line with its result in <code>lineItems</code> or <code>errors</code> in the response. </p>"""
    amount: "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_amount.GetUsageLinesEstimatedCostAmount"
    """<p> The usage amount to price for the usage line in the usage type's pricing unit. This value must be 0 or greater. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostInput) -> dict:
    out: dict = {}
    out["serviceCode"] = value["service_code"]
    out["usageType"] = value["usage_type"]
    out["operation"] = value["operation"]
    out["key"] = value["key"]
    out["amount"] = (
        "NaN"
        if value["amount"] != value["amount"]
        else "Infinity"
        if value["amount"] == float("inf")
        else "-Infinity"
        if value["amount"] == float("-inf")
        else value["amount"]
    )
    return out

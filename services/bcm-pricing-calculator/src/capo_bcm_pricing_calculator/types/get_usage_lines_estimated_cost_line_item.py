"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostLineItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_estimated_cost
    import capo_bcm_pricing_calculator.types.key
    import capo_bcm_pricing_calculator.types.operation
    import capo_bcm_pricing_calculator.types.service_code
    import capo_bcm_pricing_calculator.types.usage_type


class GetUsageLinesEstimatedCostLineItem(TypedDict, closed=True):
    key: "capo_bcm_pricing_calculator.types.key.Key"
    """<p> The key of the usage line in the request. </p>"""
    service_code: NotRequired[
        "capo_bcm_pricing_calculator.types.service_code.ServiceCode"
    ]
    """<p> The Amazon Web Services service code of the usage line. </p>"""
    usage_type: NotRequired["capo_bcm_pricing_calculator.types.usage_type.UsageType"]
    """<p> The usage type of the usage line. </p>"""
    operation: NotRequired["capo_bcm_pricing_calculator.types.operation.Operation"]
    """<p> The operation of the usage line. </p>"""
    estimated_cost: NotRequired[
        "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_estimated_cost.GetUsageLinesEstimatedCostEstimatedCost"
    ]
    """<p> The estimated cost of the usage amount in the request. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostLineItem) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    if "service_code" in value:
        out["serviceCode"] = value["service_code"]
    if "usage_type" in value:
        out["usageType"] = value["usage_type"]
    if "operation" in value:
        out["operation"] = value["operation"]
    if "estimated_cost" in value:
        import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_estimated_cost

        out["estimatedCost"] = (
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_estimated_cost.serialize_aws_json_1_0(
                value["estimated_cost"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetUsageLinesEstimatedCostLineItem:
    out: GetUsageLinesEstimatedCostLineItem = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("serviceCode") is not None:
        out["service_code"] = data["serviceCode"]
    if data.get("usageType") is not None:
        out["usage_type"] = data["usageType"]
    if data.get("operation") is not None:
        out["operation"] = data["operation"]
    if data.get("estimatedCost") is not None:
        import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_estimated_cost

        out["estimated_cost"] = (
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_estimated_cost.deserialize_aws_json_1_0(
                data["estimatedCost"]
            )
        )
    return out

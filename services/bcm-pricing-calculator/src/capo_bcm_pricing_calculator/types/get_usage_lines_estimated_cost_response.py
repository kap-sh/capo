"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.currency_code
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_errors
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item_list
    import capo_bcm_pricing_calculator.types.rate_type


class GetUsageLinesEstimatedCostResponse(TypedDict, closed=True):
    rate_type: NotRequired["capo_bcm_pricing_calculator.types.rate_type.RateType"]
    """<p> The type of pricing rates used to estimate the cost of the usage lines. </p>"""
    total_cost: NotRequired["float"]
    """<p> The sum of the estimated costs of all usage lines that were priced. Usage lines returned in <code>errors</code> aren't included. </p>"""
    currency: NotRequired[
        "capo_bcm_pricing_calculator.types.currency_code.CurrencyCode"
    ]
    """<p> The currency of the costs in the response. </p>"""
    line_items: NotRequired[
        "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item_list.GetUsageLinesEstimatedCostLineItemList"
    ]
    """<p> The estimated cost of each usage line that was priced. </p>"""
    errors: NotRequired[
        "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_errors.GetUsageLinesEstimatedCostErrors"
    ]
    """<p> The usage lines that couldn't be priced, and the reason that each one couldn't be priced. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostResponse) -> dict:
    out: dict = {}
    if "rate_type" in value:
        import capo_bcm_pricing_calculator.types.rate_type

        out["rateType"] = (
            capo_bcm_pricing_calculator.types.rate_type.serialize_aws_json_1_0(
                value["rate_type"]
            )
        )
    if "total_cost" in value:
        out["totalCost"] = (
            "NaN"
            if value["total_cost"] != value["total_cost"]
            else "Infinity"
            if value["total_cost"] == float("inf")
            else "-Infinity"
            if value["total_cost"] == float("-inf")
            else value["total_cost"]
        )
    if "currency" in value:
        import capo_bcm_pricing_calculator.types.currency_code

        out["currency"] = (
            capo_bcm_pricing_calculator.types.currency_code.serialize_aws_json_1_0(
                value["currency"]
            )
        )
    if "line_items" in value:
        import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item_list

        out["lineItems"] = (
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item_list.serialize_aws_json_1_0(
                value["line_items"]
            )
        )
    if "errors" in value:
        import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_errors

        out["errors"] = (
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_errors.serialize_aws_json_1_0(
                value["errors"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetUsageLinesEstimatedCostResponse:
    out: GetUsageLinesEstimatedCostResponse = {}  # type: ignore[typeddict-item]
    if data.get("rateType") is not None:
        import capo_bcm_pricing_calculator.types.rate_type

        out["rate_type"] = (
            capo_bcm_pricing_calculator.types.rate_type.deserialize_aws_json_1_0(
                data["rateType"]
            )
        )
    if data.get("totalCost") is not None:
        out["total_cost"] = float(data["totalCost"])
    if data.get("currency") is not None:
        import capo_bcm_pricing_calculator.types.currency_code

        out["currency"] = (
            capo_bcm_pricing_calculator.types.currency_code.deserialize_aws_json_1_0(
                data["currency"]
            )
        )
    if data.get("lineItems") is not None:
        import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item_list

        out["line_items"] = (
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_line_item_list.deserialize_aws_json_1_0(
                data["lineItems"]
            )
        )
    if data.get("errors") is not None:
        import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_errors

        out["errors"] = (
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_errors.deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out

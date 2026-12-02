"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input_list
    import capo_bcm_pricing_calculator.types.rate_type


class GetUsageLinesEstimatedCostRequest(TypedDict, closed=True):
    usage: "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input_list.GetUsageLinesEstimatedCostInputList"
    """<p> The usage lines that you want to estimate. You can include up to 500 usage lines in a request. </p>"""
    rate_type: "capo_bcm_pricing_calculator.types.rate_type.RateType"
    """<p> The type of pricing rates to use to estimate the cost of the usage lines. You can only use a rate type that your Pricing Calculator rate preferences allow. If you use billing transfer as a bill source account, you can only use BEFORE_DISCOUNTS </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostRequest) -> dict:
    out: dict = {}
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input_list

    out["usage"] = (
        capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input_list.serialize_aws_json_1_0(
            value["usage"]
        )
    )
    import capo_bcm_pricing_calculator.types.rate_type

    out["rateType"] = (
        capo_bcm_pricing_calculator.types.rate_type.serialize_aws_json_1_0(
            value["rate_type"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetUsageLinesEstimatedCostRequest:
    out: GetUsageLinesEstimatedCostRequest = {}  # type: ignore[typeddict-item]
    if data.get("usage") is not None:
        import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input_list

        out["usage"] = (
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_input_list.deserialize_aws_json_1_0(
                data["usage"]
            )
        )
    else:
        out["usage"] = []
    if data.get("rateType") is not None:
        import capo_bcm_pricing_calculator.types.rate_type

        out["rate_type"] = (
            capo_bcm_pricing_calculator.types.rate_type.deserialize_aws_json_1_0(
                data["rateType"]
            )
        )
    else:
        import typing

        out["rate_type"] = typing.cast(
            "capo_bcm_pricing_calculator.types.rate_type.RateType", ""
        )
    return out

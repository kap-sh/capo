"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#GetUsageLinesEstimatedCostError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error_code
    import capo_bcm_pricing_calculator.types.key
    import capo_bcm_pricing_calculator.types.operation
    import capo_bcm_pricing_calculator.types.service_code
    import capo_bcm_pricing_calculator.types.usage_type


class GetUsageLinesEstimatedCostError(TypedDict, closed=True):
    key: "capo_bcm_pricing_calculator.types.key.Key"
    """<p> The key of the usage line in the request that couldn't be priced. </p>"""
    service_code: "capo_bcm_pricing_calculator.types.service_code.ServiceCode"
    """<p> The Amazon Web Services service code of the usage line that couldn't be priced. </p>"""
    usage_type: "capo_bcm_pricing_calculator.types.usage_type.UsageType"
    """<p> The usage type of the usage line that couldn't be priced. </p>"""
    operation: "capo_bcm_pricing_calculator.types.operation.Operation"
    """<p> The operation of the usage line that couldn't be priced. </p>"""
    error_code: "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error_code.GetUsageLinesEstimatedCostErrorCode"
    """<p> The code associated with the error. </p>"""
    error_message: "str"
    """<p> The message that describes the error. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetUsageLinesEstimatedCostError) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["serviceCode"] = value["service_code"]
    out["usageType"] = value["usage_type"]
    out["operation"] = value["operation"]
    import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error_code

    out["errorCode"] = (
        capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error_code.serialize_aws_json_1_0(
            value["error_code"]
        )
    )
    out["errorMessage"] = value["error_message"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetUsageLinesEstimatedCostError:
    out: GetUsageLinesEstimatedCostError = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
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
    if data.get("errorCode") is not None:
        import capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error_code

        out["error_code"] = (
            capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error_code.deserialize_aws_json_1_0(
                data["errorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_bcm_pricing_calculator.types.get_usage_lines_estimated_cost_error_code.GetUsageLinesEstimatedCostErrorCode",
            "",
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    else:
        out["error_message"] = ""
    return out

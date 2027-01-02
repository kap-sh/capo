"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#CreateWorkloadEstimateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.client_token
    import capo_bcm_pricing_calculator.types.tags
    import capo_bcm_pricing_calculator.types.workload_estimate_name
    import capo_bcm_pricing_calculator.types.workload_estimate_rate_type


class CreateWorkloadEstimateRequest(TypedDict, closed=True):
    name: (
        "capo_bcm_pricing_calculator.types.workload_estimate_name.WorkloadEstimateName"
    )
    """<p> A descriptive name for the workload estimate. </p>"""
    client_token: NotRequired[
        "capo_bcm_pricing_calculator.types.client_token.ClientToken"
    ]
    """<p> A unique, case-sensitive identifier to ensure idempotency of the request. </p>"""
    rate_type: NotRequired[
        "capo_bcm_pricing_calculator.types.workload_estimate_rate_type.WorkloadEstimateRateType"
    ]
    """<p> The type of pricing rates for the estimate. You can only use a rate type that your Pricing Calculator rate preferences allow. If you use billing transfer as a bill source account, you can only use BEFORE_DISCOUNTS. </p>"""
    tags: NotRequired["capo_bcm_pricing_calculator.types.tags.Tags"]
    """<p> The tags to apply to the workload estimate. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateWorkloadEstimateRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "rate_type" in value:
        import capo_bcm_pricing_calculator.types.workload_estimate_rate_type

        out["rateType"] = (
            capo_bcm_pricing_calculator.types.workload_estimate_rate_type._serialize_aws_json_1_0(
                value["rate_type"]
            )
        )
    if "tags" in value:
        import capo_bcm_pricing_calculator.types.tags

        out["tags"] = capo_bcm_pricing_calculator.types.tags._serialize_aws_json_1_0(
            value["tags"]
        )
    return out

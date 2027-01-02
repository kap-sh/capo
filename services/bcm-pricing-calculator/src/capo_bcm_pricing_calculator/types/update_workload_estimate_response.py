"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#UpdateWorkloadEstimateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_bcm_pricing_calculator.types.currency_code
    import capo_bcm_pricing_calculator.types.resource_id
    import capo_bcm_pricing_calculator.types.workload_estimate_name
    import capo_bcm_pricing_calculator.types.workload_estimate_rate_type
    import capo_bcm_pricing_calculator.types.workload_estimate_status


class UpdateWorkloadEstimateResponse(TypedDict, closed=True):
    id: "capo_bcm_pricing_calculator.types.resource_id.ResourceId"
    """<p> The unique identifier of the updated workload estimate. </p>"""
    name: NotRequired[
        "capo_bcm_pricing_calculator.types.workload_estimate_name.WorkloadEstimateName"
    ]
    """<p> The updated name of the workload estimate. </p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p> The timestamp when the workload estimate was originally created. </p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p> The updated expiration timestamp for the workload estimate. </p>"""
    rate_type: NotRequired[
        "capo_bcm_pricing_calculator.types.workload_estimate_rate_type.WorkloadEstimateRateType"
    ]
    """<p> The type of pricing rates used for the updated estimate. </p>"""
    rate_timestamp: NotRequired["datetime.datetime"]
    """<p> The timestamp of the pricing rates used for the updated estimate. </p>"""
    status: NotRequired[
        "capo_bcm_pricing_calculator.types.workload_estimate_status.WorkloadEstimateStatus"
    ]
    """<p> The current status of the updated workload estimate. </p>"""
    total_cost: NotRequired["float"]
    """<p> The updated total estimated cost for the workload. </p>"""
    cost_currency: NotRequired[
        "capo_bcm_pricing_calculator.types.currency_code.CurrencyCode"
    ]
    """<p> The currency of the updated estimated cost. </p>"""
    failure_message: NotRequired["str"]
    """<p> An error message if the workload estimate update failed. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateWorkloadEstimateResponse:
    out: UpdateWorkloadEstimateResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("createdAt") is not None:
        import capo_bcm_pricing_calculator.types._prelude.timestamp

        out["created_at"] = (
            capo_bcm_pricing_calculator.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    if data.get("expiresAt") is not None:
        import capo_bcm_pricing_calculator.types._prelude.timestamp

        out["expires_at"] = (
            capo_bcm_pricing_calculator.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["expiresAt"]
            )
        )
    if data.get("rateType") is not None:
        import capo_bcm_pricing_calculator.types.workload_estimate_rate_type

        out["rate_type"] = (
            capo_bcm_pricing_calculator.types.workload_estimate_rate_type._deserialize_aws_json_1_0(
                data["rateType"]
            )
        )
    if data.get("rateTimestamp") is not None:
        import capo_bcm_pricing_calculator.types._prelude.timestamp

        out["rate_timestamp"] = (
            capo_bcm_pricing_calculator.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["rateTimestamp"]
            )
        )
    if data.get("status") is not None:
        import capo_bcm_pricing_calculator.types.workload_estimate_status

        out["status"] = (
            capo_bcm_pricing_calculator.types.workload_estimate_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("totalCost") is not None:
        out["total_cost"] = float(data["totalCost"])
    if data.get("costCurrency") is not None:
        import capo_bcm_pricing_calculator.types.currency_code

        out["cost_currency"] = (
            capo_bcm_pricing_calculator.types.currency_code._deserialize_aws_json_1_0(
                data["costCurrency"]
            )
        )
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    return out

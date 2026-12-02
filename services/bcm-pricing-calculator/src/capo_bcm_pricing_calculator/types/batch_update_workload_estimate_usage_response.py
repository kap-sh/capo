"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchUpdateWorkloadEstimateUsageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_errors
    import capo_bcm_pricing_calculator.types.workload_estimate_usage_items


class BatchUpdateWorkloadEstimateUsageResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_bcm_pricing_calculator.types.workload_estimate_usage_items.WorkloadEstimateUsageItems"
    ]
    """<p> Returns the list of successful usage line items that were updated for a Workload estimate. </p>"""
    errors: NotRequired[
        "capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_errors.BatchUpdateWorkloadEstimateUsageErrors"
    ]
    """<p> Returns the list of error reasons and usage line item IDs that couldn't be updated for the Workload estimate. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BatchUpdateWorkloadEstimateUsageResponse) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_bcm_pricing_calculator.types.workload_estimate_usage_items

        out["items"] = (
            capo_bcm_pricing_calculator.types.workload_estimate_usage_items.serialize_aws_json_1_0(
                value["items"]
            )
        )
    if "errors" in value:
        import capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_errors

        out["errors"] = (
            capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_errors.serialize_aws_json_1_0(
                value["errors"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> BatchUpdateWorkloadEstimateUsageResponse:
    out: BatchUpdateWorkloadEstimateUsageResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_bcm_pricing_calculator.types.workload_estimate_usage_items

        out["items"] = (
            capo_bcm_pricing_calculator.types.workload_estimate_usage_items.deserialize_aws_json_1_0(
                data["items"]
            )
        )
    if data.get("errors") is not None:
        import capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_errors

        out["errors"] = (
            capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_errors.deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out

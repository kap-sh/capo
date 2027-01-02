"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchUpdateWorkloadEstimateUsageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_entries
    import capo_bcm_pricing_calculator.types.resource_id


class BatchUpdateWorkloadEstimateUsageRequest(TypedDict, closed=True):
    workload_estimate_id: "capo_bcm_pricing_calculator.types.resource_id.ResourceId"
    """<p> The ID of the Workload estimate for which you want to modify the usage lines. </p>"""
    usage: "capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_entries.BatchUpdateWorkloadEstimateUsageEntries"
    """<p> List of usage line amounts and usage group that you want to update in a Workload estimate identified by the usage ID. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BatchUpdateWorkloadEstimateUsageRequest) -> dict:
    out: dict = {}
    out["workloadEstimateId"] = value["workload_estimate_id"]
    import capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_entries

    out["usage"] = (
        capo_bcm_pricing_calculator.types.batch_update_workload_estimate_usage_entries._serialize_aws_json_1_0(
            value["usage"]
        )
    )
    return out

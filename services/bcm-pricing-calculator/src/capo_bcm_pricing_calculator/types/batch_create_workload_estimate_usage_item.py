"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchCreateWorkloadEstimateUsageItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.account_id
    import capo_bcm_pricing_calculator.types.currency_code
    import capo_bcm_pricing_calculator.types.historical_usage_entity
    import capo_bcm_pricing_calculator.types.key
    import capo_bcm_pricing_calculator.types.operation
    import capo_bcm_pricing_calculator.types.resource_id
    import capo_bcm_pricing_calculator.types.service_code
    import capo_bcm_pricing_calculator.types.usage_group
    import capo_bcm_pricing_calculator.types.usage_type
    import capo_bcm_pricing_calculator.types.workload_estimate_cost_status
    import capo_bcm_pricing_calculator.types.workload_estimate_usage_quantity


class BatchCreateWorkloadEstimateUsageItem(TypedDict, closed=True):
    service_code: "capo_bcm_pricing_calculator.types.service_code.ServiceCode"
    """<p> The Amazon Web Services service code for this usage estimate. </p>"""
    usage_type: "capo_bcm_pricing_calculator.types.usage_type.UsageType"
    """<p> The type of usage that was estimated. </p>"""
    operation: "capo_bcm_pricing_calculator.types.operation.Operation"
    """<p> The specific operation associated with this usage estimate. </p>"""
    location: NotRequired["str"]
    """<p> The location associated with this usage estimate. </p>"""
    id: NotRequired["capo_bcm_pricing_calculator.types.resource_id.ResourceId"]
    """<p> The unique identifier assigned to the created usage estimate. </p>"""
    usage_account_id: NotRequired[
        "capo_bcm_pricing_calculator.types.account_id.AccountId"
    ]
    """<p> The Amazon Web Services account ID associated with the created usage estimate. </p>"""
    group: NotRequired["capo_bcm_pricing_calculator.types.usage_group.UsageGroup"]
    """<p> The group identifier for the created usage estimate. </p>"""
    quantity: NotRequired[
        "capo_bcm_pricing_calculator.types.workload_estimate_usage_quantity.WorkloadEstimateUsageQuantity"
    ]
    """<p> The estimated usage quantity. </p>"""
    cost: NotRequired["float"]
    """<p> The estimated cost associated with this usage. </p>"""
    currency: NotRequired[
        "capo_bcm_pricing_calculator.types.currency_code.CurrencyCode"
    ]
    """<p> The currency of the estimated cost. </p>"""
    status: NotRequired[
        "capo_bcm_pricing_calculator.types.workload_estimate_cost_status.WorkloadEstimateCostStatus"
    ]
    """<p> The current status of the created usage estimate. </p>"""
    historical_usage: NotRequired[
        "capo_bcm_pricing_calculator.types.historical_usage_entity.HistoricalUsageEntity"
    ]
    """<p> Historical usage data associated with this estimate, if available. </p>"""
    key: NotRequired["capo_bcm_pricing_calculator.types.key.Key"]
    """<p> The key of the successfully created entry. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchCreateWorkloadEstimateUsageItem:
    out: BatchCreateWorkloadEstimateUsageItem = {}  # type: ignore[typeddict-item]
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
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("usageAccountId") is not None:
        out["usage_account_id"] = data["usageAccountId"]
    if data.get("group") is not None:
        out["group"] = data["group"]
    if data.get("quantity") is not None:
        import capo_bcm_pricing_calculator.types.workload_estimate_usage_quantity

        out["quantity"] = (
            capo_bcm_pricing_calculator.types.workload_estimate_usage_quantity._deserialize_aws_json_1_0(
                data["quantity"]
            )
        )
    if data.get("cost") is not None:
        out["cost"] = float(data["cost"])
    if data.get("currency") is not None:
        import capo_bcm_pricing_calculator.types.currency_code

        out["currency"] = (
            capo_bcm_pricing_calculator.types.currency_code._deserialize_aws_json_1_0(
                data["currency"]
            )
        )
    if data.get("status") is not None:
        import capo_bcm_pricing_calculator.types.workload_estimate_cost_status

        out["status"] = (
            capo_bcm_pricing_calculator.types.workload_estimate_cost_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("historicalUsage") is not None:
        import capo_bcm_pricing_calculator.types.historical_usage_entity

        out["historical_usage"] = (
            capo_bcm_pricing_calculator.types.historical_usage_entity._deserialize_aws_json_1_0(
                data["historicalUsage"]
            )
        )
    if data.get("key") is not None:
        out["key"] = data["key"]
    return out

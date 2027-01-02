"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchCreateBillScenarioUsageModificationItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.account_id
    import capo_bcm_pricing_calculator.types.availability_zone
    import capo_bcm_pricing_calculator.types.historical_usage_entity
    import capo_bcm_pricing_calculator.types.key
    import capo_bcm_pricing_calculator.types.operation
    import capo_bcm_pricing_calculator.types.resource_id
    import capo_bcm_pricing_calculator.types.service_code
    import capo_bcm_pricing_calculator.types.usage_group
    import capo_bcm_pricing_calculator.types.usage_quantities
    import capo_bcm_pricing_calculator.types.usage_type


class BatchCreateBillScenarioUsageModificationItem(TypedDict, closed=True):
    service_code: "capo_bcm_pricing_calculator.types.service_code.ServiceCode"
    """<p> The Amazon Web Services service code for this usage modification. </p>"""
    usage_type: "capo_bcm_pricing_calculator.types.usage_type.UsageType"
    """<p> The type of usage that was modified. </p>"""
    operation: "capo_bcm_pricing_calculator.types.operation.Operation"
    """<p> The specific operation associated with this usage modification. </p>"""
    location: NotRequired["str"]
    """<p> The location associated with this usage modification. </p>"""
    availability_zone: NotRequired[
        "capo_bcm_pricing_calculator.types.availability_zone.AvailabilityZone"
    ]
    """<p> The availability zone associated with this usage modification, if applicable. </p>"""
    id: NotRequired["capo_bcm_pricing_calculator.types.resource_id.ResourceId"]
    """<p> The unique identifier assigned to the created usage modification. </p>"""
    group: NotRequired["capo_bcm_pricing_calculator.types.usage_group.UsageGroup"]
    """<p> The group identifier for the created usage modification. </p>"""
    usage_account_id: NotRequired[
        "capo_bcm_pricing_calculator.types.account_id.AccountId"
    ]
    """<p> The Amazon Web Services account ID associated with the created usage modification. </p>"""
    quantities: NotRequired[
        "capo_bcm_pricing_calculator.types.usage_quantities.UsageQuantities"
    ]
    """<p> The modified usage quantities. </p>"""
    historical_usage: NotRequired[
        "capo_bcm_pricing_calculator.types.historical_usage_entity.HistoricalUsageEntity"
    ]
    """<p> Historical usage data associated with this modification, if available. </p>"""
    key: NotRequired["capo_bcm_pricing_calculator.types.key.Key"]
    """<p> The key of the successfully created entry. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> BatchCreateBillScenarioUsageModificationItem:
    out: BatchCreateBillScenarioUsageModificationItem = {}  # type: ignore[typeddict-item]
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
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("group") is not None:
        out["group"] = data["group"]
    if data.get("usageAccountId") is not None:
        out["usage_account_id"] = data["usageAccountId"]
    if data.get("quantities") is not None:
        import capo_bcm_pricing_calculator.types.usage_quantities

        out["quantities"] = (
            capo_bcm_pricing_calculator.types.usage_quantities._deserialize_aws_json_1_0(
                data["quantities"]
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

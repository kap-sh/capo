"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationInstanceUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.account_id
    import capo_sagemaker.types.capacity_reservation_resource_usage_set
    import capo_sagemaker.types.in_use_instance_count


class CapacityReservationInstanceUsage(TypedDict, closed=True):
    account_id: NotRequired["capo_sagemaker.types.account_id.AccountId"]
    """<p>The ID of the Amazon Web Services account that uses the instances.</p>"""
    in_use_instance_count: NotRequired[
        "capo_sagemaker.types.in_use_instance_count.InUseInstanceCount"
    ]
    """<p>The number of instances that the account uses, across all resource types.</p>"""
    resources_usage: NotRequired[
        "capo_sagemaker.types.capacity_reservation_resource_usage_set.CapacityReservationResourceUsageSet"
    ]
    """<p>The instance usage for each resource type that has instances in use in the account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CapacityReservationInstanceUsage:
    out: CapacityReservationInstanceUsage = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("InUseInstanceCount") is not None:
        out["in_use_instance_count"] = data["InUseInstanceCount"]
    if data.get("ResourcesUsage") is not None:
        import capo_sagemaker.types.capacity_reservation_resource_usage_set

        out["resources_usage"] = (
            capo_sagemaker.types.capacity_reservation_resource_usage_set._deserialize_aws_json_1_1(
                data["ResourcesUsage"]
            )
        )
    return out

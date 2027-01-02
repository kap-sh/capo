"""Generated from Smithy shape ``com.amazonaws.sagemaker#InstanceMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.additional_enis
    import capo_sagemaker.types.capacity_reservation
    import capo_sagemaker.types.cluster_node_logical_id
    import capo_sagemaker.types.instance_requirements_eni_configurations


class InstanceMetadata(TypedDict, closed=True):
    customer_eni: NotRequired["str"]
    """<p>The ID of the customer-managed Elastic Network Interface (ENI) associated with the instance.</p>"""
    additional_enis: NotRequired["capo_sagemaker.types.additional_enis.AdditionalEnis"]
    """<p>Information about additional Elastic Network Interfaces (ENIs) associated with the instance.</p>"""
    instance_requirements_eni_configurations: NotRequired[
        "capo_sagemaker.types.instance_requirements_eni_configurations.InstanceRequirementsEniConfigurations"
    ]
    """<p>The ENI configurations for the instance types in the instance requirements, grouped by network interface category (for example, ENI-only or EFA with ENIs). At most one configuration per category.</p>"""
    capacity_reservation: NotRequired[
        "capo_sagemaker.types.capacity_reservation.CapacityReservation"
    ]
    """<p>Information about the Capacity Reservation used by the instance.</p>"""
    failure_message: NotRequired["str"]
    """<p>An error message describing why the instance creation or update failed, if applicable.</p>"""
    lcs_execution_state: NotRequired["str"]
    """<p>The execution state of the Lifecycle Script (LCS) for the instance.</p>"""
    node_logical_id: NotRequired[
        "capo_sagemaker.types.cluster_node_logical_id.ClusterNodeLogicalId"
    ]
    """<p>The unique logical identifier of the node within the cluster. The ID used here is the same object as in the <code>BatchAddClusterNodes</code> API.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceMetadata:
    out: InstanceMetadata = {}  # type: ignore[typeddict-item]
    if data.get("CustomerEni") is not None:
        out["customer_eni"] = data["CustomerEni"]
    if data.get("AdditionalEnis") is not None:
        import capo_sagemaker.types.additional_enis

        out["additional_enis"] = (
            capo_sagemaker.types.additional_enis._deserialize_aws_json_1_1(
                data["AdditionalEnis"]
            )
        )
    if data.get("InstanceRequirementsEniConfigurations") is not None:
        import capo_sagemaker.types.instance_requirements_eni_configurations

        out["instance_requirements_eni_configurations"] = (
            capo_sagemaker.types.instance_requirements_eni_configurations._deserialize_aws_json_1_1(
                data["InstanceRequirementsEniConfigurations"]
            )
        )
    if data.get("CapacityReservation") is not None:
        import capo_sagemaker.types.capacity_reservation

        out["capacity_reservation"] = (
            capo_sagemaker.types.capacity_reservation._deserialize_aws_json_1_1(
                data["CapacityReservation"]
            )
        )
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("LcsExecutionState") is not None:
        out["lcs_execution_state"] = data["LcsExecutionState"]
    if data.get("NodeLogicalId") is not None:
        out["node_logical_id"] = data["NodeLogicalId"]
    return out

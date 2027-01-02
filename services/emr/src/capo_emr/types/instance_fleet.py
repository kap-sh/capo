"""Generated from Smithy shape ``com.amazonaws.emr#InstanceFleet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.instance_fleet_id
    import capo_emr.types.instance_fleet_provisioning_specifications
    import capo_emr.types.instance_fleet_resizing_specifications
    import capo_emr.types.instance_fleet_status
    import capo_emr.types.instance_fleet_type
    import capo_emr.types.instance_type_specification_list
    import capo_emr.types.whole_number
    import capo_emr.types.xml_string_max_len256


class InstanceFleet(TypedDict, closed=True):
    id: NotRequired["capo_emr.types.instance_fleet_id.InstanceFleetId"]
    """<p>The unique identifier of the instance fleet.</p>"""
    name: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>A friendly name for the instance fleet.</p>"""
    status: NotRequired["capo_emr.types.instance_fleet_status.InstanceFleetStatus"]
    """<p>The current status of the instance fleet. </p>"""
    instance_fleet_type: NotRequired[
        "capo_emr.types.instance_fleet_type.InstanceFleetType"
    ]
    """<p>The node type that the instance fleet hosts. Valid values are MASTER, CORE, or TASK. </p>"""
    target_on_demand_capacity: NotRequired["capo_emr.types.whole_number.WholeNumber"]
    """<p>The target capacity of On-Demand units for the instance fleet, which determines how many On-Demand Instances to provision. When the instance fleet launches, Amazon EMR tries to provision On-Demand Instances as specified by <a>InstanceTypeConfig</a>. Each instance configuration has a specified <code>WeightedCapacity</code>. When an On-Demand Instance is provisioned, the <code>WeightedCapacity</code> units count toward the target capacity. Amazon EMR provisions instances until the target capacity is totally fulfilled, even if this results in an overage. For example, if there are 2 units remaining to fulfill capacity, and Amazon EMR can only provision an instance with a <code>WeightedCapacity</code> of 5 units, the instance is provisioned, and the target capacity is exceeded by 3 units. You can use <a>InstanceFleet$ProvisionedOnDemandCapacity</a> to determine the Spot capacity units that have been provisioned for the instance fleet.</p> <note> <p>If not specified or set to 0, only Spot Instances are provisioned for the instance fleet using <code>TargetSpotCapacity</code>. At least one of <code>TargetSpotCapacity</code> and <code>TargetOnDemandCapacity</code> should be greater than 0. For a master instance fleet, only one of <code>TargetSpotCapacity</code> and <code>TargetOnDemandCapacity</code> can be specified, and its value must be 1.</p> </note>"""
    target_spot_capacity: NotRequired["capo_emr.types.whole_number.WholeNumber"]
    """<p>The target capacity of Spot units for the instance fleet, which determines how many Spot Instances to provision. When the instance fleet launches, Amazon EMR tries to provision Spot Instances as specified by <a>InstanceTypeConfig</a>. Each instance configuration has a specified <code>WeightedCapacity</code>. When a Spot instance is provisioned, the <code>WeightedCapacity</code> units count toward the target capacity. Amazon EMR provisions instances until the target capacity is totally fulfilled, even if this results in an overage. For example, if there are 2 units remaining to fulfill capacity, and Amazon EMR can only provision an instance with a <code>WeightedCapacity</code> of 5 units, the instance is provisioned, and the target capacity is exceeded by 3 units. You can use <a>InstanceFleet$ProvisionedSpotCapacity</a> to determine the Spot capacity units that have been provisioned for the instance fleet.</p> <note> <p>If not specified or set to 0, only On-Demand Instances are provisioned for the instance fleet. At least one of <code>TargetSpotCapacity</code> and <code>TargetOnDemandCapacity</code> should be greater than 0. For a master instance fleet, only one of <code>TargetSpotCapacity</code> and <code>TargetOnDemandCapacity</code> can be specified, and its value must be 1.</p> </note>"""
    provisioned_on_demand_capacity: NotRequired[
        "capo_emr.types.whole_number.WholeNumber"
    ]
    """<p>The number of On-Demand units that have been provisioned for the instance fleet to fulfill <code>TargetOnDemandCapacity</code>. This provisioned capacity might be less than or greater than <code>TargetOnDemandCapacity</code>.</p>"""
    provisioned_spot_capacity: NotRequired["capo_emr.types.whole_number.WholeNumber"]
    """<p>The number of Spot units that have been provisioned for this instance fleet to fulfill <code>TargetSpotCapacity</code>. This provisioned capacity might be less than or greater than <code>TargetSpotCapacity</code>.</p>"""
    instance_type_specifications: NotRequired[
        "capo_emr.types.instance_type_specification_list.InstanceTypeSpecificationList"
    ]
    """<p>An array of specifications for the instance types that comprise an instance fleet.</p>"""
    launch_specifications: NotRequired[
        "capo_emr.types.instance_fleet_provisioning_specifications.InstanceFleetProvisioningSpecifications"
    ]
    """<p>Describes the launch specification for an instance fleet. </p>"""
    resize_specifications: NotRequired[
        "capo_emr.types.instance_fleet_resizing_specifications.InstanceFleetResizingSpecifications"
    ]
    """<p>The resize specification for the instance fleet.</p>"""
    context: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>Reserved.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceFleet:
    out: InstanceFleet = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_emr.types.instance_fleet_status

        out["status"] = capo_emr.types.instance_fleet_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("InstanceFleetType") is not None:
        import capo_emr.types.instance_fleet_type

        out["instance_fleet_type"] = (
            capo_emr.types.instance_fleet_type._deserialize_aws_json_1_1(
                data["InstanceFleetType"]
            )
        )
    if data.get("TargetOnDemandCapacity") is not None:
        out["target_on_demand_capacity"] = data["TargetOnDemandCapacity"]
    if data.get("TargetSpotCapacity") is not None:
        out["target_spot_capacity"] = data["TargetSpotCapacity"]
    if data.get("ProvisionedOnDemandCapacity") is not None:
        out["provisioned_on_demand_capacity"] = data["ProvisionedOnDemandCapacity"]
    if data.get("ProvisionedSpotCapacity") is not None:
        out["provisioned_spot_capacity"] = data["ProvisionedSpotCapacity"]
    if data.get("InstanceTypeSpecifications") is not None:
        import capo_emr.types.instance_type_specification_list

        out["instance_type_specifications"] = (
            capo_emr.types.instance_type_specification_list._deserialize_aws_json_1_1(
                data["InstanceTypeSpecifications"]
            )
        )
    if data.get("LaunchSpecifications") is not None:
        import capo_emr.types.instance_fleet_provisioning_specifications

        out["launch_specifications"] = (
            capo_emr.types.instance_fleet_provisioning_specifications._deserialize_aws_json_1_1(
                data["LaunchSpecifications"]
            )
        )
    if data.get("ResizeSpecifications") is not None:
        import capo_emr.types.instance_fleet_resizing_specifications

        out["resize_specifications"] = (
            capo_emr.types.instance_fleet_resizing_specifications._deserialize_aws_json_1_1(
                data["ResizeSpecifications"]
            )
        )
    if data.get("Context") is not None:
        out["context"] = data["Context"]
    return out

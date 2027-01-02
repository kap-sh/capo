"""Generated from Smithy shape ``com.amazonaws.emr#InstanceGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.auto_scaling_policy_description
    import capo_emr.types.boolean_object
    import capo_emr.types.configuration_list
    import capo_emr.types.ebs_block_device_list
    import capo_emr.types.instance_group_id
    import capo_emr.types.instance_group_status
    import capo_emr.types.instance_group_type
    import capo_emr.types.instance_type
    import capo_emr.types.integer
    import capo_emr.types.long
    import capo_emr.types.market_type
    import capo_emr.types.shrink_policy
    import capo_emr.types.string
    import capo_emr.types.xml_string_max_len256


class InstanceGroup(TypedDict, closed=True):
    id: NotRequired["capo_emr.types.instance_group_id.InstanceGroupId"]
    """<p>The identifier of the instance group.</p>"""
    name: NotRequired["capo_emr.types.string.String"]
    """<p>The name of the instance group.</p>"""
    market: NotRequired["capo_emr.types.market_type.MarketType"]
    """<p>The marketplace to provision instances for this group. Valid values are ON_DEMAND or SPOT.</p>"""
    instance_group_type: NotRequired[
        "capo_emr.types.instance_group_type.InstanceGroupType"
    ]
    """<p>The type of the instance group. Valid values are MASTER, CORE or TASK.</p>"""
    bid_price: NotRequired["capo_emr.types.string.String"]
    """<p>The bid price for each Amazon EC2 Spot Instance type as defined by <code>InstanceType</code>. Expressed in USD. If neither <code>BidPrice</code> nor <code>BidPriceAsPercentageOfOnDemandPrice</code> is provided, <code>BidPriceAsPercentageOfOnDemandPrice</code> defaults to 100%.</p>"""
    instance_type: NotRequired["capo_emr.types.instance_type.InstanceType"]
    """<p>The Amazon EC2 instance type for all instances in the instance group.</p>"""
    requested_instance_count: NotRequired["capo_emr.types.integer.Integer"]
    """<p>The target number of instances for the instance group.</p>"""
    running_instance_count: NotRequired["capo_emr.types.integer.Integer"]
    """<p>The number of instances currently running in this instance group.</p>"""
    status: NotRequired["capo_emr.types.instance_group_status.InstanceGroupStatus"]
    """<p>The current status of the instance group.</p>"""
    configurations: NotRequired["capo_emr.types.configuration_list.ConfigurationList"]
    """<note> <p>Amazon EMR releases 4.x or later.</p> </note> <p>The list of configurations supplied for an Amazon EMR cluster instance group. You can specify a separate configuration for each instance group (master, core, and task).</p>"""
    configurations_version: NotRequired["capo_emr.types.long.Long"]
    """<p>The version number of the requested configuration specification for this instance group.</p>"""
    last_successfully_applied_configurations: NotRequired[
        "capo_emr.types.configuration_list.ConfigurationList"
    ]
    """<p>A list of configurations that were successfully applied for an instance group last time.</p>"""
    last_successfully_applied_configurations_version: NotRequired[
        "capo_emr.types.long.Long"
    ]
    """<p>The version number of a configuration specification that was successfully applied for an instance group last time. </p>"""
    ebs_block_devices: NotRequired[
        "capo_emr.types.ebs_block_device_list.EbsBlockDeviceList"
    ]
    """<p>The EBS block devices that are mapped to this instance group.</p>"""
    ebs_optimized: NotRequired["capo_emr.types.boolean_object.BooleanObject"]
    """<p>If the instance group is EBS-optimized. An Amazon EBS-optimized instance uses an optimized configuration stack and provides additional, dedicated capacity for Amazon EBS I/O.</p>"""
    shrink_policy: NotRequired["capo_emr.types.shrink_policy.ShrinkPolicy"]
    """<p>Policy for customizing shrink operations.</p>"""
    auto_scaling_policy: NotRequired[
        "capo_emr.types.auto_scaling_policy_description.AutoScalingPolicyDescription"
    ]
    """<p>An automatic scaling policy for a core instance group or task instance group in an Amazon EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon EC2 instances in response to the value of a CloudWatch metric. See PutAutoScalingPolicy.</p>"""
    custom_ami_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The custom AMI ID to use for the provisioned instance group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceGroup:
    out: InstanceGroup = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Market") is not None:
        import capo_emr.types.market_type

        out["market"] = capo_emr.types.market_type._deserialize_aws_json_1_1(
            data["Market"]
        )
    if data.get("InstanceGroupType") is not None:
        import capo_emr.types.instance_group_type

        out["instance_group_type"] = (
            capo_emr.types.instance_group_type._deserialize_aws_json_1_1(
                data["InstanceGroupType"]
            )
        )
    if data.get("BidPrice") is not None:
        out["bid_price"] = data["BidPrice"]
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("RequestedInstanceCount") is not None:
        out["requested_instance_count"] = data["RequestedInstanceCount"]
    if data.get("RunningInstanceCount") is not None:
        out["running_instance_count"] = data["RunningInstanceCount"]
    if data.get("Status") is not None:
        import capo_emr.types.instance_group_status

        out["status"] = capo_emr.types.instance_group_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Configurations") is not None:
        import capo_emr.types.configuration_list

        out["configurations"] = (
            capo_emr.types.configuration_list._deserialize_aws_json_1_1(
                data["Configurations"]
            )
        )
    if data.get("ConfigurationsVersion") is not None:
        out["configurations_version"] = data["ConfigurationsVersion"]
    if data.get("LastSuccessfullyAppliedConfigurations") is not None:
        import capo_emr.types.configuration_list

        out["last_successfully_applied_configurations"] = (
            capo_emr.types.configuration_list._deserialize_aws_json_1_1(
                data["LastSuccessfullyAppliedConfigurations"]
            )
        )
    if data.get("LastSuccessfullyAppliedConfigurationsVersion") is not None:
        out["last_successfully_applied_configurations_version"] = data[
            "LastSuccessfullyAppliedConfigurationsVersion"
        ]
    if data.get("EbsBlockDevices") is not None:
        import capo_emr.types.ebs_block_device_list

        out["ebs_block_devices"] = (
            capo_emr.types.ebs_block_device_list._deserialize_aws_json_1_1(
                data["EbsBlockDevices"]
            )
        )
    if data.get("EbsOptimized") is not None:
        out["ebs_optimized"] = data["EbsOptimized"]
    if data.get("ShrinkPolicy") is not None:
        import capo_emr.types.shrink_policy

        out["shrink_policy"] = capo_emr.types.shrink_policy._deserialize_aws_json_1_1(
            data["ShrinkPolicy"]
        )
    if data.get("AutoScalingPolicy") is not None:
        import capo_emr.types.auto_scaling_policy_description

        out["auto_scaling_policy"] = (
            capo_emr.types.auto_scaling_policy_description._deserialize_aws_json_1_1(
                data["AutoScalingPolicy"]
            )
        )
    if data.get("CustomAmiId") is not None:
        out["custom_ami_id"] = data["CustomAmiId"]
    return out

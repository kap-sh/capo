"""Generated from Smithy shape ``com.amazonaws.pcs#ComputeNodeGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_pcs.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_pcs.types.ami_id
    import capo_pcs.types.compute_node_group_name
    import capo_pcs.types.compute_node_group_slurm_configuration
    import capo_pcs.types.compute_node_group_status
    import capo_pcs.types.custom_launch_template
    import capo_pcs.types.error_info_list
    import capo_pcs.types.instance_health_checks
    import capo_pcs.types.instance_list
    import capo_pcs.types.instance_profile_arn
    import capo_pcs.types.key_pair_name
    import capo_pcs.types.launch_template_mode
    import capo_pcs.types.node_lifecycle_actions
    import capo_pcs.types.purchase_option
    import capo_pcs.types.scaling_configuration
    import capo_pcs.types.security_group_id_list
    import capo_pcs.types.spot_options
    import capo_pcs.types.subnet_id_list


class ComputeNodeGroup(TypedDict, closed=True):
    ami_id: NotRequired["capo_pcs.types.ami_id.AmiId"]
    """<p>The ID of the Amazon Machine Image (AMI) that PCS uses to launch instances. If not present, PCS uses the AMI ID specified in the custom launch template.</p>"""
    security_group_ids: NotRequired[
        "capo_pcs.types.security_group_id_list.SecurityGroupIdList"
    ]
    """<p>The IDs of the EC2 security groups configured directly on the compute node group. PCS uses these security groups instead of the security groups in the custom launch template. This value isn't present if security groups aren't configured directly on the compute node group. In that case, PCS uses the security groups in the custom launch template.</p>"""
    ssh_key_name: NotRequired["capo_pcs.types.key_pair_name.KeyPairName"]
    """<p>The name of the EC2 key pair configured directly on the compute node group. PCS uses this key pair instead of the key pair in the custom launch template. This value isn't present if a key pair isn't configured directly on the compute node group. In that case, PCS uses the key pair in the custom launch template, if one is specified.</p>"""
    name: "capo_pcs.types.compute_node_group_name.ComputeNodeGroupName"
    """<p>The name that identifies the compute node group.</p>"""
    id: "str"
    """<p>The generated unique ID of the compute node group.</p>"""
    arn: "str"
    """<p>The unique Amazon Resource Name (ARN) of the compute node group.</p>"""
    cluster_id: "str"
    """<p>The ID of the cluster of the compute node group.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time the resource was created.</p>"""
    modified_at: "datetime.datetime"
    """<p>The date and time the resource was modified.</p>"""
    status: "capo_pcs.types.compute_node_group_status.ComputeNodeGroupStatus"
    """<p>The provisioning status of the compute node group.</p> <note> <p>The provisioning status doesn't indicate the overall health of the compute node group.</p> </note> <important> <p>The resource enters the <code>SUSPENDING</code> and <code>SUSPENDED</code> states when the scheduler is beyond end of life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if its status is <code>SUSPENDED</code>. For more information, see <a href="https://docs.aws.amazon.com/pcs/latest/userguide/slurm-versions_faq.html">Frequently asked questions about Slurm versions in PCS</a> in the <i>PCS User Guide</i>.</p> </important>"""
    subnet_ids: "capo_pcs.types.subnet_id_list.SubnetIdList"
    """<p>The list of subnet IDs where instances are provisioned by the compute node group. The subnets must be in the same VPC as the cluster.</p>"""
    purchase_option: NotRequired["capo_pcs.types.purchase_option.PurchaseOption"]
    """<p>Specifies how EC2 instances are purchased on your behalf. PCS supports On-Demand Instances, Spot Instances, Interruptible Capacity Reservations, On-Demand Capacity Reservations, and Amazon EC2 Capacity Blocks for ML. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html">Amazon EC2 billing and purchasing options</a> in the <i>Amazon Elastic Compute Cloud User Guide</i>. For more information about PCS support for Capacity Blocks, see <a href="https://docs.aws.amazon.com/pcs/latest/userguide/capacity-blocks.html">Using Amazon EC2 Capacity Blocks for ML with PCS</a> in the <i>PCS User Guide</i>. For more information about PCS support for interruptible capacity reservations, see <a href="https://docs.aws.amazon.com/pcs/latest/userguide/capacity-reservations-iodcr.html">Using I-ODCRs with PCS</a> in the <i>PCS User Guide</i>. Choose On-Demand if you plan to use an On-Demand Capacity Reservation (ODCR). For more information, see <a href="https://docs.aws.amazon.com/pcs/latest/userguide/capacity-reservations-odcr.html">Using ODCRs with PCS</a>. If you don't provide this option, it defaults to On-Demand.</p>"""
    launch_template_mode: "capo_pcs.types.launch_template_mode.LaunchTemplateMode"
    """<p>Indicates whether the compute node group uses a custom launch template or a launch template that PCS manages. The default value is <code>CUSTOM</code>.</p> <p>Valid values:</p> <ul> <li> <p> <code>CUSTOM</code> – The compute node group uses the launch template in <code>customLaunchTemplate</code>.</p> </li> <li> <p> <code>MANAGED</code> – PCS creates and manages the launch template.</p> </li> </ul>"""
    custom_launch_template: NotRequired[
        "capo_pcs.types.custom_launch_template.CustomLaunchTemplate"
    ]
    """<p>The custom Amazon EC2 launch template associated with the compute node group. This value is present when <code>launchTemplateMode</code> is <code>CUSTOM</code> and isn't present when <code>launchTemplateMode</code> is <code>MANAGED</code>.</p>"""
    iam_instance_profile_arn: "capo_pcs.types.instance_profile_arn.InstanceProfileArn"
    """<p>The Amazon Resource Name (ARN) of the IAM instance profile used to pass an IAM role when launching EC2 instances. The role contained in your instance profile must have the <code>pcs:RegisterComputeNodeGroupInstance</code> permission and the role name must start with <code>AWSPCS</code> or must have the path <code>/aws-pcs/</code>. For more information, see <a href="https://docs.aws.amazon.com/pcs/latest/userguide/security-instance-profiles.html">IAM instance profiles for PCS</a> in the <i>PCS User Guide</i>.</p>"""
    scaling_configuration: "capo_pcs.types.scaling_configuration.ScalingConfiguration"
    instance_configs: "capo_pcs.types.instance_list.InstanceList"
    """<p>A list of EC2 instance configurations that PCS can provision in the compute node group.</p>"""
    spot_options: NotRequired["capo_pcs.types.spot_options.SpotOptions"]
    slurm_configuration: NotRequired[
        "capo_pcs.types.compute_node_group_slurm_configuration.ComputeNodeGroupSlurmConfiguration"
    ]
    node_lifecycle_actions: NotRequired[
        "capo_pcs.types.node_lifecycle_actions.NodeLifecycleActions"
    ]
    """<p>The lifecycle actions to run on compute nodes in the compute node group. Use lifecycle actions to run custom scripts at defined stages of a compute node's lifecycle, such as when a compute node finishes bootstrapping or becomes ready to accept jobs.</p>"""
    instance_health_checks: NotRequired[
        "capo_pcs.types.instance_health_checks.InstanceHealthChecks"
    ]
    """<p>The instance health check settings of the compute node group. Instance health checks detect faults on instances in the compute node group and respond with the repair action that you choose.</p>"""
    error_info: NotRequired["capo_pcs.types.error_info_list.ErrorInfoList"]
    """<p>The list of errors that occurred during compute node group provisioning.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ComputeNodeGroup) -> dict:
    out: dict = {}
    if "ami_id" in value:
        out["amiId"] = value["ami_id"]
    if "security_group_ids" in value:
        import capo_pcs.types.security_group_id_list

        out["securityGroupIds"] = (
            capo_pcs.types.security_group_id_list.serialize_aws_json_1_0(
                value["security_group_ids"]
            )
        )
    if "ssh_key_name" in value:
        out["sshKeyName"] = value["ssh_key_name"]
    out["name"] = value["name"]
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["clusterId"] = value["cluster_id"]
    import capo_pcs._protocol.serialize

    out["createdAt"] = capo_pcs._protocol.serialize.fmt_date_time(value["created_at"])
    import capo_pcs._protocol.serialize

    out["modifiedAt"] = capo_pcs._protocol.serialize.fmt_date_time(value["modified_at"])
    import capo_pcs.types.compute_node_group_status

    out["status"] = capo_pcs.types.compute_node_group_status.serialize_aws_json_1_0(
        value["status"]
    )
    import capo_pcs.types.subnet_id_list

    out["subnetIds"] = capo_pcs.types.subnet_id_list.serialize_aws_json_1_0(
        value["subnet_ids"]
    )
    if "purchase_option" in value:
        import capo_pcs.types.purchase_option

        out["purchaseOption"] = capo_pcs.types.purchase_option.serialize_aws_json_1_0(
            value["purchase_option"]
        )
    import capo_pcs.types.launch_template_mode

    out["launchTemplateMode"] = (
        capo_pcs.types.launch_template_mode.serialize_aws_json_1_0(
            value.get("launch_template_mode", "CUSTOM")
        )
    )
    if "custom_launch_template" in value:
        import capo_pcs.types.custom_launch_template

        out["customLaunchTemplate"] = (
            capo_pcs.types.custom_launch_template.serialize_aws_json_1_0(
                value["custom_launch_template"]
            )
        )
    out["iamInstanceProfileArn"] = value["iam_instance_profile_arn"]
    import capo_pcs.types.scaling_configuration

    out["scalingConfiguration"] = (
        capo_pcs.types.scaling_configuration.serialize_aws_json_1_0(
            value["scaling_configuration"]
        )
    )
    import capo_pcs.types.instance_list

    out["instanceConfigs"] = capo_pcs.types.instance_list.serialize_aws_json_1_0(
        value["instance_configs"]
    )
    if "spot_options" in value:
        import capo_pcs.types.spot_options

        out["spotOptions"] = capo_pcs.types.spot_options.serialize_aws_json_1_0(
            value["spot_options"]
        )
    if "slurm_configuration" in value:
        import capo_pcs.types.compute_node_group_slurm_configuration

        out["slurmConfiguration"] = (
            capo_pcs.types.compute_node_group_slurm_configuration.serialize_aws_json_1_0(
                value["slurm_configuration"]
            )
        )
    if "node_lifecycle_actions" in value:
        import capo_pcs.types.node_lifecycle_actions

        out["nodeLifecycleActions"] = (
            capo_pcs.types.node_lifecycle_actions.serialize_aws_json_1_0(
                value["node_lifecycle_actions"]
            )
        )
    if "instance_health_checks" in value:
        import capo_pcs.types.instance_health_checks

        out["instanceHealthChecks"] = (
            capo_pcs.types.instance_health_checks.serialize_aws_json_1_0(
                value["instance_health_checks"]
            )
        )
    if "error_info" in value:
        import capo_pcs.types.error_info_list

        out["errorInfo"] = capo_pcs.types.error_info_list.serialize_aws_json_1_0(
            value["error_info"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ComputeNodeGroup:
    out: ComputeNodeGroup = {}  # type: ignore[typeddict-item]
    if data.get("amiId") is not None:
        out["ami_id"] = data["amiId"]
    if data.get("securityGroupIds") is not None:
        import capo_pcs.types.security_group_id_list

        out["security_group_ids"] = (
            capo_pcs.types.security_group_id_list.deserialize_aws_json_1_0(
                data["securityGroupIds"]
            )
        )
    if data.get("sshKeyName") is not None:
        out["ssh_key_name"] = data["sshKeyName"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("clusterId") is not None:
        out["cluster_id"] = data["clusterId"]
    else:
        out["cluster_id"] = ""
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("modifiedAt") is not None:
        import datetime

        out["modified_at"] = datetime.datetime.fromisoformat(
            data["modifiedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["modified_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("status") is not None:
        import capo_pcs.types.compute_node_group_status

        out["status"] = (
            capo_pcs.types.compute_node_group_status.deserialize_aws_json_1_0(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_pcs.types.compute_node_group_status.ComputeNodeGroupStatus", ""
        )
    if data.get("subnetIds") is not None:
        import capo_pcs.types.subnet_id_list

        out["subnet_ids"] = capo_pcs.types.subnet_id_list.deserialize_aws_json_1_0(
            data["subnetIds"]
        )
    else:
        out["subnet_ids"] = []
    if data.get("purchaseOption") is not None:
        import capo_pcs.types.purchase_option

        out["purchase_option"] = (
            capo_pcs.types.purchase_option.deserialize_aws_json_1_0(
                data["purchaseOption"]
            )
        )
    if data.get("launchTemplateMode") is not None:
        import capo_pcs.types.launch_template_mode

        out["launch_template_mode"] = (
            capo_pcs.types.launch_template_mode.deserialize_aws_json_1_0(
                data["launchTemplateMode"]
            )
        )
    else:
        out["launch_template_mode"] = "CUSTOM"
    if data.get("customLaunchTemplate") is not None:
        import capo_pcs.types.custom_launch_template

        out["custom_launch_template"] = (
            capo_pcs.types.custom_launch_template.deserialize_aws_json_1_0(
                data["customLaunchTemplate"]
            )
        )
    if data.get("iamInstanceProfileArn") is not None:
        out["iam_instance_profile_arn"] = data["iamInstanceProfileArn"]
    else:
        out["iam_instance_profile_arn"] = ""
    if data.get("scalingConfiguration") is not None:
        import capo_pcs.types.scaling_configuration

        out["scaling_configuration"] = (
            capo_pcs.types.scaling_configuration.deserialize_aws_json_1_0(
                data["scalingConfiguration"]
            )
        )
    else:
        raise DeserializationError("ComputeNodeGroup.scaling_configuration required")
    if data.get("instanceConfigs") is not None:
        import capo_pcs.types.instance_list

        out["instance_configs"] = capo_pcs.types.instance_list.deserialize_aws_json_1_0(
            data["instanceConfigs"]
        )
    else:
        out["instance_configs"] = []
    if data.get("spotOptions") is not None:
        import capo_pcs.types.spot_options

        out["spot_options"] = capo_pcs.types.spot_options.deserialize_aws_json_1_0(
            data["spotOptions"]
        )
    if data.get("slurmConfiguration") is not None:
        import capo_pcs.types.compute_node_group_slurm_configuration

        out["slurm_configuration"] = (
            capo_pcs.types.compute_node_group_slurm_configuration.deserialize_aws_json_1_0(
                data["slurmConfiguration"]
            )
        )
    if data.get("nodeLifecycleActions") is not None:
        import capo_pcs.types.node_lifecycle_actions

        out["node_lifecycle_actions"] = (
            capo_pcs.types.node_lifecycle_actions.deserialize_aws_json_1_0(
                data["nodeLifecycleActions"]
            )
        )
    if data.get("instanceHealthChecks") is not None:
        import capo_pcs.types.instance_health_checks

        out["instance_health_checks"] = (
            capo_pcs.types.instance_health_checks.deserialize_aws_json_1_0(
                data["instanceHealthChecks"]
            )
        )
    if data.get("errorInfo") is not None:
        import capo_pcs.types.error_info_list

        out["error_info"] = capo_pcs.types.error_info_list.deserialize_aws_json_1_0(
            data["errorInfo"]
        )
    return out

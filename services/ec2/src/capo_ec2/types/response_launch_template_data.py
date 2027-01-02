"""Generated from Smithy shape ``com.amazonaws.ec2#ResponseLaunchTemplateData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.credit_specification
    import capo_ec2.types.elastic_gpu_specification_response_list
    import capo_ec2.types.instance_requirements
    import capo_ec2.types.instance_type
    import capo_ec2.types.launch_template_block_device_mapping_list
    import capo_ec2.types.launch_template_capacity_reservation_specification_response
    import capo_ec2.types.launch_template_cpu_options
    import capo_ec2.types.launch_template_elastic_inference_accelerator_response_list
    import capo_ec2.types.launch_template_enclave_options
    import capo_ec2.types.launch_template_hibernation_options
    import capo_ec2.types.launch_template_iam_instance_profile_specification
    import capo_ec2.types.launch_template_instance_maintenance_options
    import capo_ec2.types.launch_template_instance_market_options
    import capo_ec2.types.launch_template_instance_metadata_options
    import capo_ec2.types.launch_template_instance_network_interface_specification_list
    import capo_ec2.types.launch_template_instance_secondary_interface_specification_list
    import capo_ec2.types.launch_template_license_list
    import capo_ec2.types.launch_template_network_performance_options
    import capo_ec2.types.launch_template_placement
    import capo_ec2.types.launch_template_private_dns_name_options
    import capo_ec2.types.launch_template_tag_specification_list
    import capo_ec2.types.launch_templates_monitoring
    import capo_ec2.types.operator_response
    import capo_ec2.types.sensitive_user_data
    import capo_ec2.types.shutdown_behavior
    import capo_ec2.types.string
    import capo_ec2.types.value_string_list


class ResponseLaunchTemplateData(TypedDict, closed=True):
    kernel_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the kernel, if applicable.</p>"""
    ebs_optimized: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the instance is optimized for Amazon EBS I/O. </p>"""
    iam_instance_profile: NotRequired[
        "capo_ec2.types.launch_template_iam_instance_profile_specification.LaunchTemplateIamInstanceProfileSpecification"
    ]
    """<p>The IAM instance profile.</p>"""
    block_device_mappings: NotRequired[
        "capo_ec2.types.launch_template_block_device_mapping_list.LaunchTemplateBlockDeviceMappingList"
    ]
    """<p>The block device mappings.</p>"""
    network_interfaces: NotRequired[
        "capo_ec2.types.launch_template_instance_network_interface_specification_list.LaunchTemplateInstanceNetworkInterfaceSpecificationList"
    ]
    """<p>The network interfaces.</p>"""
    image_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the AMI or a Systems Manager parameter. The Systems Manager parameter will resolve to the ID of the AMI at instance launch.</p> <p>The value depends on what you specified in the request. The possible values are:</p> <ul> <li> <p>If an AMI ID was specified in the request, then this is the AMI ID.</p> </li> <li> <p>If a Systems Manager parameter was specified in the request, and <code>ResolveAlias</code> was configured as <code>true</code>, then this is the AMI ID that the parameter is mapped to in the Parameter Store.</p> </li> <li> <p>If a Systems Manager parameter was specified in the request, and <code>ResolveAlias</code> was configured as <code>false</code>, then this is the parameter value.</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/create-launch-template.html#use-an-ssm-parameter-instead-of-an-ami-id">Use a Systems Manager parameter instead of an AMI ID</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    instance_type: NotRequired["capo_ec2.types.instance_type.InstanceType"]
    """<p>The instance type.</p>"""
    key_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the key pair.</p>"""
    monitoring: NotRequired[
        "capo_ec2.types.launch_templates_monitoring.LaunchTemplatesMonitoring"
    ]
    """<p>The monitoring for the instance.</p>"""
    placement: NotRequired[
        "capo_ec2.types.launch_template_placement.LaunchTemplatePlacement"
    ]
    """<p>The placement of the instance.</p>"""
    ram_disk_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the RAM disk, if applicable.</p>"""
    disable_api_termination: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>If set to <code>true</code>, indicates that the instance cannot be terminated using the Amazon EC2 console, command line tool, or API.</p>"""
    instance_initiated_shutdown_behavior: NotRequired[
        "capo_ec2.types.shutdown_behavior.ShutdownBehavior"
    ]
    """<p>Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the operating system command for system shutdown).</p>"""
    user_data: NotRequired["capo_ec2.types.sensitive_user_data.SensitiveUserData"]
    """<p>The user data for the instance. </p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.launch_template_tag_specification_list.LaunchTemplateTagSpecificationList"
    ]
    """<p>The tags that are applied to the resources that are created during instance launch.</p>"""
    elastic_gpu_specifications: NotRequired[
        "capo_ec2.types.elastic_gpu_specification_response_list.ElasticGpuSpecificationResponseList"
    ]
    """<p>Deprecated.</p> <note> <p>Amazon Elastic Graphics reached end of life on January 8, 2024.</p> </note>"""
    elastic_inference_accelerators: NotRequired[
        "capo_ec2.types.launch_template_elastic_inference_accelerator_response_list.LaunchTemplateElasticInferenceAcceleratorResponseList"
    ]
    """<note> <p>Amazon Elastic Inference is no longer available.</p> </note> <p>An elastic inference accelerator to associate with the instance. Elastic inference accelerators are a resource you can attach to your Amazon EC2 instances to accelerate your Deep Learning (DL) inference workloads.</p> <p>You cannot specify accelerators from different generations in the same request.</p>"""
    security_group_ids: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The security group IDs.</p>"""
    security_groups: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The security group names.</p>"""
    instance_market_options: NotRequired[
        "capo_ec2.types.launch_template_instance_market_options.LaunchTemplateInstanceMarketOptions"
    ]
    """<p>The market (purchasing) option for the instances.</p>"""
    credit_specification: NotRequired[
        "capo_ec2.types.credit_specification.CreditSpecification"
    ]
    """<p>The credit option for CPU usage of the instance.</p>"""
    cpu_options: NotRequired[
        "capo_ec2.types.launch_template_cpu_options.LaunchTemplateCpuOptions"
    ]
    """<p>The CPU options for the instance. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html">CPU options for Amazon EC2 instances</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    capacity_reservation_specification: NotRequired[
        "capo_ec2.types.launch_template_capacity_reservation_specification_response.LaunchTemplateCapacityReservationSpecificationResponse"
    ]
    """<p>Information about the Capacity Reservation targeting option.</p>"""
    license_specifications: NotRequired[
        "capo_ec2.types.launch_template_license_list.LaunchTemplateLicenseList"
    ]
    """<p>The license configurations.</p>"""
    hibernation_options: NotRequired[
        "capo_ec2.types.launch_template_hibernation_options.LaunchTemplateHibernationOptions"
    ]
    """<p>Indicates whether an instance is configured for hibernation. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html">Hibernate your Amazon EC2 instance</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    metadata_options: NotRequired[
        "capo_ec2.types.launch_template_instance_metadata_options.LaunchTemplateInstanceMetadataOptions"
    ]
    """<p>The metadata options for the instance. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html">Configure the Instance Metadata Service options</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    enclave_options: NotRequired[
        "capo_ec2.types.launch_template_enclave_options.LaunchTemplateEnclaveOptions"
    ]
    """<p>Indicates whether the instance is enabled for Amazon Web Services Nitro Enclaves.</p>"""
    instance_requirements: NotRequired[
        "capo_ec2.types.instance_requirements.InstanceRequirements"
    ]
    """<p>The attributes for the instance types. When you specify instance attributes, Amazon EC2 will identify instance types with these attributes.</p> <p>If you specify <code>InstanceRequirements</code>, you can't specify <code>InstanceTypes</code>.</p>"""
    private_dns_name_options: NotRequired[
        "capo_ec2.types.launch_template_private_dns_name_options.LaunchTemplatePrivateDnsNameOptions"
    ]
    """<p>The options for the instance hostname.</p>"""
    maintenance_options: NotRequired[
        "capo_ec2.types.launch_template_instance_maintenance_options.LaunchTemplateInstanceMaintenanceOptions"
    ]
    """<p>The maintenance options for your instance.</p>"""
    disable_api_stop: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the instance is enabled for stop protection. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-stop-protection.html">Enable stop protection for your EC2 instances</a> in the <i>Amazon EC2 User Guide</i>.</p>"""
    operator: NotRequired["capo_ec2.types.operator_response.OperatorResponse"]
    """<p>The entity that manages the launch template.</p>"""
    network_performance_options: NotRequired[
        "capo_ec2.types.launch_template_network_performance_options.LaunchTemplateNetworkPerformanceOptions"
    ]
    """<p>Contains the launch template settings for network performance options for your instance.</p>"""
    secondary_interfaces: NotRequired[
        "capo_ec2.types.launch_template_instance_secondary_interface_specification_list.LaunchTemplateInstanceSecondaryInterfaceSpecificationList"
    ]
    """<p>The secondary interfaces associated with the launch template.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ResponseLaunchTemplateData:
    out: ResponseLaunchTemplateData = {}  # type: ignore[typeddict-item]
    child_kernel_id = el.find("kernelId")
    if child_kernel_id is not None:
        out["kernel_id"] = str(child_kernel_id.text or "")
    child_ebs_optimized = el.find("ebsOptimized")
    if child_ebs_optimized is not None:
        out["ebs_optimized"] = (child_ebs_optimized.text or "").lower() == "true"
    child_iam_instance_profile = el.find("iamInstanceProfile")
    if child_iam_instance_profile is not None:
        import capo_ec2.types.launch_template_iam_instance_profile_specification

        out["iam_instance_profile"] = (
            capo_ec2.types.launch_template_iam_instance_profile_specification._deserialize_ec2_query(
                child_iam_instance_profile
            )
        )
    child_block_device_mappings = el.find("blockDeviceMappingSet")
    if child_block_device_mappings is not None:
        import capo_ec2.types.launch_template_block_device_mapping_list

        out["block_device_mappings"] = (
            capo_ec2.types.launch_template_block_device_mapping_list._deserialize_ec2_query(
                child_block_device_mappings
            )
        )
    child_network_interfaces = el.find("networkInterfaceSet")
    if child_network_interfaces is not None:
        import capo_ec2.types.launch_template_instance_network_interface_specification_list

        out["network_interfaces"] = (
            capo_ec2.types.launch_template_instance_network_interface_specification_list._deserialize_ec2_query(
                child_network_interfaces
            )
        )
    child_image_id = el.find("imageId")
    if child_image_id is not None:
        out["image_id"] = str(child_image_id.text or "")
    child_instance_type = el.find("instanceType")
    if child_instance_type is not None:
        import capo_ec2.types.instance_type

        out["instance_type"] = capo_ec2.types.instance_type._deserialize_ec2_query(
            child_instance_type
        )
    child_key_name = el.find("keyName")
    if child_key_name is not None:
        out["key_name"] = str(child_key_name.text or "")
    child_monitoring = el.find("monitoring")
    if child_monitoring is not None:
        import capo_ec2.types.launch_templates_monitoring

        out["monitoring"] = (
            capo_ec2.types.launch_templates_monitoring._deserialize_ec2_query(
                child_monitoring
            )
        )
    child_placement = el.find("placement")
    if child_placement is not None:
        import capo_ec2.types.launch_template_placement

        out["placement"] = (
            capo_ec2.types.launch_template_placement._deserialize_ec2_query(
                child_placement
            )
        )
    child_ram_disk_id = el.find("ramDiskId")
    if child_ram_disk_id is not None:
        out["ram_disk_id"] = str(child_ram_disk_id.text or "")
    child_disable_api_termination = el.find("disableApiTermination")
    if child_disable_api_termination is not None:
        out["disable_api_termination"] = (
            child_disable_api_termination.text or ""
        ).lower() == "true"
    child_instance_initiated_shutdown_behavior = el.find(
        "instanceInitiatedShutdownBehavior"
    )
    if child_instance_initiated_shutdown_behavior is not None:
        import capo_ec2.types.shutdown_behavior

        out["instance_initiated_shutdown_behavior"] = (
            capo_ec2.types.shutdown_behavior._deserialize_ec2_query(
                child_instance_initiated_shutdown_behavior
            )
        )
    child_user_data = el.find("userData")
    if child_user_data is not None:
        out["user_data"] = str(child_user_data.text or "")
    child_tag_specifications = el.find("tagSpecificationSet")
    if child_tag_specifications is not None:
        import capo_ec2.types.launch_template_tag_specification_list

        out["tag_specifications"] = (
            capo_ec2.types.launch_template_tag_specification_list._deserialize_ec2_query(
                child_tag_specifications
            )
        )
    child_elastic_gpu_specifications = el.find("elasticGpuSpecificationSet")
    if child_elastic_gpu_specifications is not None:
        import capo_ec2.types.elastic_gpu_specification_response_list

        out["elastic_gpu_specifications"] = (
            capo_ec2.types.elastic_gpu_specification_response_list._deserialize_ec2_query(
                child_elastic_gpu_specifications
            )
        )
    child_elastic_inference_accelerators = el.find("elasticInferenceAcceleratorSet")
    if child_elastic_inference_accelerators is not None:
        import capo_ec2.types.launch_template_elastic_inference_accelerator_response_list

        out["elastic_inference_accelerators"] = (
            capo_ec2.types.launch_template_elastic_inference_accelerator_response_list._deserialize_ec2_query(
                child_elastic_inference_accelerators
            )
        )
    child_security_group_ids = el.find("securityGroupIdSet")
    if child_security_group_ids is not None:
        import capo_ec2.types.value_string_list

        out["security_group_ids"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_security_group_ids
            )
        )
    child_security_groups = el.find("securityGroupSet")
    if child_security_groups is not None:
        import capo_ec2.types.value_string_list

        out["security_groups"] = (
            capo_ec2.types.value_string_list._deserialize_ec2_query(
                child_security_groups
            )
        )
    child_instance_market_options = el.find("instanceMarketOptions")
    if child_instance_market_options is not None:
        import capo_ec2.types.launch_template_instance_market_options

        out["instance_market_options"] = (
            capo_ec2.types.launch_template_instance_market_options._deserialize_ec2_query(
                child_instance_market_options
            )
        )
    child_credit_specification = el.find("creditSpecification")
    if child_credit_specification is not None:
        import capo_ec2.types.credit_specification

        out["credit_specification"] = (
            capo_ec2.types.credit_specification._deserialize_ec2_query(
                child_credit_specification
            )
        )
    child_cpu_options = el.find("cpuOptions")
    if child_cpu_options is not None:
        import capo_ec2.types.launch_template_cpu_options

        out["cpu_options"] = (
            capo_ec2.types.launch_template_cpu_options._deserialize_ec2_query(
                child_cpu_options
            )
        )
    child_capacity_reservation_specification = el.find(
        "capacityReservationSpecification"
    )
    if child_capacity_reservation_specification is not None:
        import capo_ec2.types.launch_template_capacity_reservation_specification_response

        out["capacity_reservation_specification"] = (
            capo_ec2.types.launch_template_capacity_reservation_specification_response._deserialize_ec2_query(
                child_capacity_reservation_specification
            )
        )
    child_license_specifications = el.find("licenseSet")
    if child_license_specifications is not None:
        import capo_ec2.types.launch_template_license_list

        out["license_specifications"] = (
            capo_ec2.types.launch_template_license_list._deserialize_ec2_query(
                child_license_specifications
            )
        )
    child_hibernation_options = el.find("hibernationOptions")
    if child_hibernation_options is not None:
        import capo_ec2.types.launch_template_hibernation_options

        out["hibernation_options"] = (
            capo_ec2.types.launch_template_hibernation_options._deserialize_ec2_query(
                child_hibernation_options
            )
        )
    child_metadata_options = el.find("metadataOptions")
    if child_metadata_options is not None:
        import capo_ec2.types.launch_template_instance_metadata_options

        out["metadata_options"] = (
            capo_ec2.types.launch_template_instance_metadata_options._deserialize_ec2_query(
                child_metadata_options
            )
        )
    child_enclave_options = el.find("enclaveOptions")
    if child_enclave_options is not None:
        import capo_ec2.types.launch_template_enclave_options

        out["enclave_options"] = (
            capo_ec2.types.launch_template_enclave_options._deserialize_ec2_query(
                child_enclave_options
            )
        )
    child_instance_requirements = el.find("instanceRequirements")
    if child_instance_requirements is not None:
        import capo_ec2.types.instance_requirements

        out["instance_requirements"] = (
            capo_ec2.types.instance_requirements._deserialize_ec2_query(
                child_instance_requirements
            )
        )
    child_private_dns_name_options = el.find("privateDnsNameOptions")
    if child_private_dns_name_options is not None:
        import capo_ec2.types.launch_template_private_dns_name_options

        out["private_dns_name_options"] = (
            capo_ec2.types.launch_template_private_dns_name_options._deserialize_ec2_query(
                child_private_dns_name_options
            )
        )
    child_maintenance_options = el.find("maintenanceOptions")
    if child_maintenance_options is not None:
        import capo_ec2.types.launch_template_instance_maintenance_options

        out["maintenance_options"] = (
            capo_ec2.types.launch_template_instance_maintenance_options._deserialize_ec2_query(
                child_maintenance_options
            )
        )
    child_disable_api_stop = el.find("disableApiStop")
    if child_disable_api_stop is not None:
        out["disable_api_stop"] = (child_disable_api_stop.text or "").lower() == "true"
    child_operator = el.find("operator")
    if child_operator is not None:
        import capo_ec2.types.operator_response

        out["operator"] = capo_ec2.types.operator_response._deserialize_ec2_query(
            child_operator
        )
    child_network_performance_options = el.find("networkPerformanceOptions")
    if child_network_performance_options is not None:
        import capo_ec2.types.launch_template_network_performance_options

        out["network_performance_options"] = (
            capo_ec2.types.launch_template_network_performance_options._deserialize_ec2_query(
                child_network_performance_options
            )
        )
    child_secondary_interfaces = el.find("secondaryInterfaceSet")
    if child_secondary_interfaces is not None:
        import capo_ec2.types.launch_template_instance_secondary_interface_specification_list

        out["secondary_interfaces"] = (
            capo_ec2.types.launch_template_instance_secondary_interface_specification_list._deserialize_ec2_query(
                child_secondary_interfaces
            )
        )
    return out


def _redact_sensitive(value: ResponseLaunchTemplateData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_data" in value:
        out["user_data"] = "*** Sensitive Data Redacted ***"
    return out

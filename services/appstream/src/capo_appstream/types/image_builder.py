"""Generated from Smithy shape ``com.amazonaws.appstream#ImageBuilder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.access_endpoint_list
    import capo_appstream.types.appstream_agent_version
    import capo_appstream.types.arn
    import capo_appstream.types.boolean_object
    import capo_appstream.types.domain_join_info
    import capo_appstream.types.image_builder_agent_access_config
    import capo_appstream.types.image_builder_state
    import capo_appstream.types.image_builder_state_change_reason
    import capo_appstream.types.latest_appstream_agent_version
    import capo_appstream.types.network_access_configuration
    import capo_appstream.types.platform_type
    import capo_appstream.types.resource_errors
    import capo_appstream.types.string
    import capo_appstream.types.timestamp
    import capo_appstream.types.volume_config
    import capo_appstream.types.vpc_config


class ImageBuilder(TypedDict, closed=True):
    name: NotRequired["capo_appstream.types.string.String"]
    """<p>The name of the image builder.</p>"""
    arn: NotRequired["capo_appstream.types.arn.Arn"]
    """<p>The ARN for the image builder.</p>"""
    image_arn: NotRequired["capo_appstream.types.arn.Arn"]
    """<p>The ARN of the image from which this builder was created.</p>"""
    description: NotRequired["capo_appstream.types.string.String"]
    """<p>The description to display.</p>"""
    display_name: NotRequired["capo_appstream.types.string.String"]
    """<p>The image builder name to display.</p>"""
    vpc_config: NotRequired["capo_appstream.types.vpc_config.VpcConfig"]
    """<p>The VPC configuration of the image builder.</p>"""
    instance_type: NotRequired["capo_appstream.types.string.String"]
    """<p>The instance type for the image builder. The following instance types are available:</p> <ul> <li> <p>stream.standard.small</p> </li> <li> <p>stream.standard.medium</p> </li> <li> <p>stream.standard.large</p> </li> <li> <p>stream.compute.large</p> </li> <li> <p>stream.compute.xlarge</p> </li> <li> <p>stream.compute.2xlarge</p> </li> <li> <p>stream.compute.4xlarge</p> </li> <li> <p>stream.compute.8xlarge</p> </li> <li> <p>stream.memory.large</p> </li> <li> <p>stream.memory.xlarge</p> </li> <li> <p>stream.memory.2xlarge</p> </li> <li> <p>stream.memory.4xlarge</p> </li> <li> <p>stream.memory.8xlarge</p> </li> <li> <p>stream.memory.z1d.large</p> </li> <li> <p>stream.memory.z1d.xlarge</p> </li> <li> <p>stream.memory.z1d.2xlarge</p> </li> <li> <p>stream.memory.z1d.3xlarge</p> </li> <li> <p>stream.memory.z1d.6xlarge</p> </li> <li> <p>stream.memory.z1d.12xlarge</p> </li> <li> <p>stream.graphics.g4dn.xlarge</p> </li> <li> <p>stream.graphics.g4dn.2xlarge</p> </li> <li> <p>stream.graphics.g4dn.4xlarge</p> </li> <li> <p>stream.graphics.g4dn.8xlarge</p> </li> <li> <p>stream.graphics.g4dn.12xlarge</p> </li> <li> <p>stream.graphics.g4dn.16xlarge</p> </li> <li> <p>stream.graphics.g5.xlarge</p> </li> <li> <p>stream.graphics.g5.2xlarge</p> </li> <li> <p>stream.graphics.g5.4xlarge</p> </li> <li> <p>stream.graphics.g5.8xlarge</p> </li> <li> <p>stream.graphics.g5.16xlarge</p> </li> <li> <p>stream.graphics.g5.12xlarge</p> </li> <li> <p>stream.graphics.g5.24xlarge</p> </li> <li> <p>stream.graphics.g6.xlarge</p> </li> <li> <p>stream.graphics.g6.2xlarge</p> </li> <li> <p>stream.graphics.g6.4xlarge</p> </li> <li> <p>stream.graphics.g6.8xlarge</p> </li> <li> <p>stream.graphics.g6.16xlarge</p> </li> <li> <p>stream.graphics.g6.12xlarge</p> </li> <li> <p>stream.graphics.g6.24xlarge</p> </li> <li> <p>stream.graphics.gr6.4xlarge</p> </li> <li> <p>stream.graphics.gr6.8xlarge</p> </li> <li> <p>stream.graphics.g6f.large</p> </li> <li> <p>stream.graphics.g6f.xlarge</p> </li> <li> <p>stream.graphics.g6f.2xlarge</p> </li> <li> <p>stream.graphics.g6f.4xlarge</p> </li> <li> <p>stream.graphics.gr6f.4xlarge</p> </li> <li> <p>stream.graphics.g7.2xlarge</p> </li> <li> <p>stream.graphics.g7.4xlarge</p> </li> <li> <p>stream.graphics.g7.8xlarge</p> </li> <li> <p>stream.graphics.g7.12xlarge</p> </li> <li> <p>stream.graphics.g7.24xlarge</p> </li> <li> <p>stream.graphics.g7.48xlarge</p> </li> </ul>"""
    platform: NotRequired["capo_appstream.types.platform_type.PlatformType"]
    """<p>The operating system platform of the image builder.</p>"""
    iam_role_arn: NotRequired["capo_appstream.types.arn.Arn"]
    """<p>The ARN of the IAM role that is applied to the image builder. To assume a role, the image builder calls the AWS Security Token Service (STS) <code>AssumeRole</code> API operation and passes the ARN of the role to use. The operation creates a new session with temporary credentials. WorkSpaces Applications retrieves the temporary credentials and creates the <b>appstream_machine_role</b> credential profile on the instance.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/using-iam-roles-to-grant-permissions-to-applications-scripts-streaming-instances.html">Using an IAM Role to Grant Permissions to Applications and Scripts Running on WorkSpaces Applications Streaming Instances</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>"""
    state: NotRequired["capo_appstream.types.image_builder_state.ImageBuilderState"]
    """<p>The state of the image builder.</p>"""
    state_change_reason: NotRequired[
        "capo_appstream.types.image_builder_state_change_reason.ImageBuilderStateChangeReason"
    ]
    """<p>The reason why the last state change occurred.</p>"""
    created_time: NotRequired["capo_appstream.types.timestamp.Timestamp"]
    """<p>The time stamp when the image builder was created.</p>"""
    enable_default_internet_access: NotRequired[
        "capo_appstream.types.boolean_object.BooleanObject"
    ]
    """<p>Enables or disables default internet access for the image builder.</p>"""
    domain_join_info: NotRequired[
        "capo_appstream.types.domain_join_info.DomainJoinInfo"
    ]
    """<p>The name of the directory and organizational unit (OU) to use to join the image builder to a Microsoft Active Directory domain. </p>"""
    network_access_configuration: NotRequired[
        "capo_appstream.types.network_access_configuration.NetworkAccessConfiguration"
    ]
    """<p>The network details for the image builder.</p>"""
    image_builder_errors: NotRequired[
        "capo_appstream.types.resource_errors.ResourceErrors"
    ]
    """<p>The image builder errors.</p>"""
    appstream_agent_version: NotRequired[
        "capo_appstream.types.appstream_agent_version.AppstreamAgentVersion"
    ]
    """<p>The version of the WorkSpaces Applications agent that is currently being used by the image builder. </p>"""
    access_endpoints: NotRequired[
        "capo_appstream.types.access_endpoint_list.AccessEndpointList"
    ]
    """<p>The list of virtual private cloud (VPC) interface endpoint objects. Administrators can connect to the image builder only through the specified endpoints.</p>"""
    root_volume_config: NotRequired["capo_appstream.types.volume_config.VolumeConfig"]
    """<p>The current configuration of the root volume for the image builder, including the storage size in GB.</p>"""
    disable_imdsv1: NotRequired["capo_appstream.types.boolean_object.BooleanObject"]
    """<p>Indicates whether Instance Metadata Service Version 1 (IMDSv1) is disabled for the image builder.</p>"""
    latest_appstream_agent_version: NotRequired[
        "capo_appstream.types.latest_appstream_agent_version.LatestAppstreamAgentVersion"
    ]
    """<p>Indicates whether the image builder is using the latest WorkSpaces Applications agent version or not.</p>"""
    agent_access_config: NotRequired[
        "capo_appstream.types.image_builder_agent_access_config.ImageBuilderAgentAccessConfig"
    ]
    """<p>The agent access configuration of the image builder, if agent access is enabled.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageBuilder:
    out: ImageBuilder = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ImageArn") is not None:
        out["image_arn"] = data["ImageArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("VpcConfig") is not None:
        import capo_appstream.types.vpc_config

        out["vpc_config"] = capo_appstream.types.vpc_config._deserialize_aws_json_1_1(
            data["VpcConfig"]
        )
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("Platform") is not None:
        import capo_appstream.types.platform_type

        out["platform"] = capo_appstream.types.platform_type._deserialize_aws_json_1_1(
            data["Platform"]
        )
    if data.get("IamRoleArn") is not None:
        out["iam_role_arn"] = data["IamRoleArn"]
    if data.get("State") is not None:
        import capo_appstream.types.image_builder_state

        out["state"] = (
            capo_appstream.types.image_builder_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StateChangeReason") is not None:
        import capo_appstream.types.image_builder_state_change_reason

        out["state_change_reason"] = (
            capo_appstream.types.image_builder_state_change_reason._deserialize_aws_json_1_1(
                data["StateChangeReason"]
            )
        )
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedTime"]
        )
    if data.get("EnableDefaultInternetAccess") is not None:
        out["enable_default_internet_access"] = data["EnableDefaultInternetAccess"]
    if data.get("DomainJoinInfo") is not None:
        import capo_appstream.types.domain_join_info

        out["domain_join_info"] = (
            capo_appstream.types.domain_join_info._deserialize_aws_json_1_1(
                data["DomainJoinInfo"]
            )
        )
    if data.get("NetworkAccessConfiguration") is not None:
        import capo_appstream.types.network_access_configuration

        out["network_access_configuration"] = (
            capo_appstream.types.network_access_configuration._deserialize_aws_json_1_1(
                data["NetworkAccessConfiguration"]
            )
        )
    if data.get("ImageBuilderErrors") is not None:
        import capo_appstream.types.resource_errors

        out["image_builder_errors"] = (
            capo_appstream.types.resource_errors._deserialize_aws_json_1_1(
                data["ImageBuilderErrors"]
            )
        )
    if data.get("AppstreamAgentVersion") is not None:
        out["appstream_agent_version"] = data["AppstreamAgentVersion"]
    if data.get("AccessEndpoints") is not None:
        import capo_appstream.types.access_endpoint_list

        out["access_endpoints"] = (
            capo_appstream.types.access_endpoint_list._deserialize_aws_json_1_1(
                data["AccessEndpoints"]
            )
        )
    if data.get("RootVolumeConfig") is not None:
        import capo_appstream.types.volume_config

        out["root_volume_config"] = (
            capo_appstream.types.volume_config._deserialize_aws_json_1_1(
                data["RootVolumeConfig"]
            )
        )
    if data.get("DisableIMDSV1") is not None:
        out["disable_imdsv1"] = data["DisableIMDSV1"]
    if data.get("LatestAppstreamAgentVersion") is not None:
        import capo_appstream.types.latest_appstream_agent_version

        out["latest_appstream_agent_version"] = (
            capo_appstream.types.latest_appstream_agent_version._deserialize_aws_json_1_1(
                data["LatestAppstreamAgentVersion"]
            )
        )
    if data.get("AgentAccessConfig") is not None:
        import capo_appstream.types.image_builder_agent_access_config

        out["agent_access_config"] = (
            capo_appstream.types.image_builder_agent_access_config._deserialize_aws_json_1_1(
                data["AgentAccessConfig"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ImageBuilder:
    out: ImageBuilder = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ImageArn") is not None:
        out["image_arn"] = data["ImageArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("VpcConfig") is not None:
        import capo_appstream.types.vpc_config

        out["vpc_config"] = capo_appstream.types.vpc_config._deserialize_cbor(
            data["VpcConfig"]
        )
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("Platform") is not None:
        import capo_appstream.types.platform_type

        out["platform"] = capo_appstream.types.platform_type._deserialize_cbor(
            data["Platform"]
        )
    if data.get("IamRoleArn") is not None:
        out["iam_role_arn"] = data["IamRoleArn"]
    if data.get("State") is not None:
        import capo_appstream.types.image_builder_state

        out["state"] = capo_appstream.types.image_builder_state._deserialize_cbor(
            data["State"]
        )
    if data.get("StateChangeReason") is not None:
        import capo_appstream.types.image_builder_state_change_reason

        out["state_change_reason"] = (
            capo_appstream.types.image_builder_state_change_reason._deserialize_cbor(
                data["StateChangeReason"]
            )
        )
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_cbor(
            data["CreatedTime"]
        )
    if data.get("EnableDefaultInternetAccess") is not None:
        out["enable_default_internet_access"] = data["EnableDefaultInternetAccess"]
    if data.get("DomainJoinInfo") is not None:
        import capo_appstream.types.domain_join_info

        out["domain_join_info"] = (
            capo_appstream.types.domain_join_info._deserialize_cbor(
                data["DomainJoinInfo"]
            )
        )
    if data.get("NetworkAccessConfiguration") is not None:
        import capo_appstream.types.network_access_configuration

        out["network_access_configuration"] = (
            capo_appstream.types.network_access_configuration._deserialize_cbor(
                data["NetworkAccessConfiguration"]
            )
        )
    if data.get("ImageBuilderErrors") is not None:
        import capo_appstream.types.resource_errors

        out["image_builder_errors"] = (
            capo_appstream.types.resource_errors._deserialize_cbor(
                data["ImageBuilderErrors"]
            )
        )
    if data.get("AppstreamAgentVersion") is not None:
        out["appstream_agent_version"] = data["AppstreamAgentVersion"]
    if data.get("AccessEndpoints") is not None:
        import capo_appstream.types.access_endpoint_list

        out["access_endpoints"] = (
            capo_appstream.types.access_endpoint_list._deserialize_cbor(
                data["AccessEndpoints"]
            )
        )
    if data.get("RootVolumeConfig") is not None:
        import capo_appstream.types.volume_config

        out["root_volume_config"] = (
            capo_appstream.types.volume_config._deserialize_cbor(
                data["RootVolumeConfig"]
            )
        )
    if data.get("DisableIMDSV1") is not None:
        out["disable_imdsv1"] = data["DisableIMDSV1"]
    if data.get("LatestAppstreamAgentVersion") is not None:
        import capo_appstream.types.latest_appstream_agent_version

        out["latest_appstream_agent_version"] = (
            capo_appstream.types.latest_appstream_agent_version._deserialize_cbor(
                data["LatestAppstreamAgentVersion"]
            )
        )
    if data.get("AgentAccessConfig") is not None:
        import capo_appstream.types.image_builder_agent_access_config

        out["agent_access_config"] = (
            capo_appstream.types.image_builder_agent_access_config._deserialize_cbor(
                data["AgentAccessConfig"]
            )
        )
    return out

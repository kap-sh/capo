"""Generated from Smithy shape ``com.amazonaws.workspaces#RegisterWorkspaceDirectoryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.active_directory_config
    import capo_workspaces.types.arn
    import capo_workspaces.types.boolean_object
    import capo_workspaces.types.directory_id
    import capo_workspaces.types.microsoft_entra_config
    import capo_workspaces.types.subnet_ids
    import capo_workspaces.types.tag_list
    import capo_workspaces.types.tenancy
    import capo_workspaces.types.user_identity_type
    import capo_workspaces.types.workspace_directory_description
    import capo_workspaces.types.workspace_directory_name
    import capo_workspaces.types.workspace_os_user_mode
    import capo_workspaces.types.workspace_type


class RegisterWorkspaceDirectoryRequest(TypedDict, closed=True):
    directory_id: NotRequired["capo_workspaces.types.directory_id.DirectoryId"]
    """<p>The identifier of the directory. You cannot register a directory if it does not have a status of Active. If the directory does not have a status of Active, you will receive an InvalidResourceStateException error. If you have already registered the maximum number of directories that you can register with Amazon WorkSpaces, you will receive a ResourceLimitExceededException error. Deregister directories that you are not using for WorkSpaces, and try again.</p>"""
    subnet_ids: NotRequired["capo_workspaces.types.subnet_ids.SubnetIds"]
    """<p>The identifiers of the subnets for your virtual private cloud (VPC). Make sure that the subnets are in supported Availability Zones. The subnets must also be in separate Availability Zones. If these conditions are not met, you will receive an OperationNotSupportedException error.</p>"""
    enable_self_service: NotRequired[
        "capo_workspaces.types.boolean_object.BooleanObject"
    ]
    """<p>Indicates whether self-service capabilities are enabled or disabled.</p>"""
    tenancy: NotRequired["capo_workspaces.types.tenancy.Tenancy"]
    """<p>Indicates whether your WorkSpace directory is dedicated or shared. To use Bring Your Own License (BYOL) images, this value must be set to <code>DEDICATED</code> and your Amazon Web Services account must be enabled for BYOL. If your account has not been enabled for BYOL, you will receive an InvalidParameterValuesException error. For more information about BYOL images, see <a href="https://docs.aws.amazon.com/workspaces/latest/adminguide/byol-windows-images.html">Bring Your Own Windows Desktop Images</a>.</p>"""
    tags: NotRequired["capo_workspaces.types.tag_list.TagList"]
    """<p>The tags associated with the directory.</p>"""
    workspace_directory_name: NotRequired[
        "capo_workspaces.types.workspace_directory_name.WorkspaceDirectoryName"
    ]
    """<p>The name of the directory to register.</p>"""
    workspace_directory_description: NotRequired[
        "capo_workspaces.types.workspace_directory_description.WorkspaceDirectoryDescription"
    ]
    """<p>Description of the directory to register.</p>"""
    user_identity_type: NotRequired[
        "capo_workspaces.types.user_identity_type.UserIdentityType"
    ]
    """<p>The type of identity management the user is using.</p>"""
    workspace_os_user_mode: NotRequired[
        "capo_workspaces.types.workspace_os_user_mode.WorkspaceOSUserMode"
    ]
    """<p>Indicates how users are set up on the WorkSpace operating system. To use local users with an AWS IAM Identity Center directory, specify <code>LOCAL_USER</code>.</p>"""
    idc_instance_arn: NotRequired["capo_workspaces.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the identity center instance.</p>"""
    microsoft_entra_config: NotRequired[
        "capo_workspaces.types.microsoft_entra_config.MicrosoftEntraConfig"
    ]
    """<p>The details about Microsoft Entra config.</p>"""
    workspace_type: NotRequired["capo_workspaces.types.workspace_type.WorkspaceType"]
    """<p>Indicates whether the directory's WorkSpace type is personal or pools.</p>"""
    active_directory_config: NotRequired[
        "capo_workspaces.types.active_directory_config.ActiveDirectoryConfig"
    ]
    """<p>The active directory config of the directory.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegisterWorkspaceDirectoryRequest) -> dict:
    out: dict = {}
    if "directory_id" in value:
        out["DirectoryId"] = value["directory_id"]
    if "subnet_ids" in value:
        import capo_workspaces.types.subnet_ids

        out["SubnetIds"] = capo_workspaces.types.subnet_ids._serialize_aws_json_1_1(
            value["subnet_ids"]
        )
    if "enable_self_service" in value:
        out["EnableSelfService"] = value["enable_self_service"]
    if "tenancy" in value:
        import capo_workspaces.types.tenancy

        out["Tenancy"] = capo_workspaces.types.tenancy._serialize_aws_json_1_1(
            value["tenancy"]
        )
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    if "workspace_directory_name" in value:
        out["WorkspaceDirectoryName"] = value["workspace_directory_name"]
    if "workspace_directory_description" in value:
        out["WorkspaceDirectoryDescription"] = value["workspace_directory_description"]
    if "user_identity_type" in value:
        import capo_workspaces.types.user_identity_type

        out["UserIdentityType"] = (
            capo_workspaces.types.user_identity_type._serialize_aws_json_1_1(
                value["user_identity_type"]
            )
        )
    if "workspace_os_user_mode" in value:
        import capo_workspaces.types.workspace_os_user_mode

        out["WorkspaceOsUserMode"] = (
            capo_workspaces.types.workspace_os_user_mode._serialize_aws_json_1_1(
                value["workspace_os_user_mode"]
            )
        )
    if "idc_instance_arn" in value:
        out["IdcInstanceArn"] = value["idc_instance_arn"]
    if "microsoft_entra_config" in value:
        import capo_workspaces.types.microsoft_entra_config

        out["MicrosoftEntraConfig"] = (
            capo_workspaces.types.microsoft_entra_config._serialize_aws_json_1_1(
                value["microsoft_entra_config"]
            )
        )
    if "workspace_type" in value:
        import capo_workspaces.types.workspace_type

        out["WorkspaceType"] = (
            capo_workspaces.types.workspace_type._serialize_aws_json_1_1(
                value["workspace_type"]
            )
        )
    if "active_directory_config" in value:
        import capo_workspaces.types.active_directory_config

        out["ActiveDirectoryConfig"] = (
            capo_workspaces.types.active_directory_config._serialize_aws_json_1_1(
                value["active_directory_config"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RegisterWorkspaceDirectoryRequest) -> dict:
    out: dict = {}
    if "directory_id" in value:
        out["DirectoryId"] = value["directory_id"]
    if "subnet_ids" in value:
        import capo_workspaces.types.subnet_ids

        out["SubnetIds"] = capo_workspaces.types.subnet_ids._serialize_cbor(
            value["subnet_ids"]
        )
    if "enable_self_service" in value:
        out["EnableSelfService"] = value["enable_self_service"]
    if "tenancy" in value:
        import capo_workspaces.types.tenancy

        out["Tenancy"] = capo_workspaces.types.tenancy._serialize_cbor(value["tenancy"])
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list._serialize_cbor(value["tags"])
    if "workspace_directory_name" in value:
        out["WorkspaceDirectoryName"] = value["workspace_directory_name"]
    if "workspace_directory_description" in value:
        out["WorkspaceDirectoryDescription"] = value["workspace_directory_description"]
    if "user_identity_type" in value:
        import capo_workspaces.types.user_identity_type

        out["UserIdentityType"] = (
            capo_workspaces.types.user_identity_type._serialize_cbor(
                value["user_identity_type"]
            )
        )
    if "workspace_os_user_mode" in value:
        import capo_workspaces.types.workspace_os_user_mode

        out["WorkspaceOsUserMode"] = (
            capo_workspaces.types.workspace_os_user_mode._serialize_cbor(
                value["workspace_os_user_mode"]
            )
        )
    if "idc_instance_arn" in value:
        out["IdcInstanceArn"] = value["idc_instance_arn"]
    if "microsoft_entra_config" in value:
        import capo_workspaces.types.microsoft_entra_config

        out["MicrosoftEntraConfig"] = (
            capo_workspaces.types.microsoft_entra_config._serialize_cbor(
                value["microsoft_entra_config"]
            )
        )
    if "workspace_type" in value:
        import capo_workspaces.types.workspace_type

        out["WorkspaceType"] = capo_workspaces.types.workspace_type._serialize_cbor(
            value["workspace_type"]
        )
    if "active_directory_config" in value:
        import capo_workspaces.types.active_directory_config

        out["ActiveDirectoryConfig"] = (
            capo_workspaces.types.active_directory_config._serialize_cbor(
                value["active_directory_config"]
            )
        )
    return out

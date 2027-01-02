"""Generated from Smithy shape ``com.amazonaws.workspaces#ImportCustomWorkspaceImageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.custom_image_protocol
    import capo_workspaces.types.image_compute_type
    import capo_workspaces.types.image_source_identifier
    import capo_workspaces.types.image_validation_mode
    import capo_workspaces.types.infrastructure_configuration_arn
    import capo_workspaces.types.os_version
    import capo_workspaces.types.platform
    import capo_workspaces.types.tag_list
    import capo_workspaces.types.workspace_image_description
    import capo_workspaces.types.workspace_image_name


class ImportCustomWorkspaceImageRequest(TypedDict, closed=True):
    image_name: "capo_workspaces.types.workspace_image_name.WorkspaceImageName"
    """<p>The name of the WorkSpace image.</p>"""
    image_description: (
        "capo_workspaces.types.workspace_image_description.WorkspaceImageDescription"
    )
    """<p>The description of the WorkSpace image.</p>"""
    compute_type: "capo_workspaces.types.image_compute_type.ImageComputeType"
    """<p>The supported compute type for the WorkSpace image.</p>"""
    protocol: "capo_workspaces.types.custom_image_protocol.CustomImageProtocol"
    """<p>The supported protocol for the WorkSpace image. Windows 11 does not support PCOIP protocol.</p>"""
    image_source: "capo_workspaces.types.image_source_identifier.ImageSourceIdentifier"
    """<p>The options for image import source.</p>"""
    infrastructure_configuration_arn: "capo_workspaces.types.infrastructure_configuration_arn.InfrastructureConfigurationArn"
    """<p>The infrastructure configuration ARN that specifies how the WorkSpace image is built.</p>"""
    platform: "capo_workspaces.types.platform.Platform"
    """<p>The platform for the WorkSpace image source.</p>"""
    os_version: "capo_workspaces.types.os_version.OSVersion"
    """<p>The OS version for the WorkSpace image source.</p>"""
    tags: NotRequired["capo_workspaces.types.tag_list.TagList"]
    """<p>The resource tags. Each WorkSpaces resource can have a maximum of 50 tags.</p>"""
    image_validation_mode: NotRequired[
        "capo_workspaces.types.image_validation_mode.ImageValidationMode"
    ]
    """<p>The image validation mode for the WorkSpace image import.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImportCustomWorkspaceImageRequest) -> dict:
    out: dict = {}
    out["ImageName"] = value["image_name"]
    out["ImageDescription"] = value["image_description"]
    import capo_workspaces.types.image_compute_type

    out["ComputeType"] = (
        capo_workspaces.types.image_compute_type._serialize_aws_json_1_1(
            value["compute_type"]
        )
    )
    import capo_workspaces.types.custom_image_protocol

    out["Protocol"] = (
        capo_workspaces.types.custom_image_protocol._serialize_aws_json_1_1(
            value["protocol"]
        )
    )
    import capo_workspaces.types.image_source_identifier

    out["ImageSource"] = (
        capo_workspaces.types.image_source_identifier._serialize_aws_json_1_1(
            value["image_source"]
        )
    )
    out["InfrastructureConfigurationArn"] = value["infrastructure_configuration_arn"]
    import capo_workspaces.types.platform

    out["Platform"] = capo_workspaces.types.platform._serialize_aws_json_1_1(
        value["platform"]
    )
    import capo_workspaces.types.os_version

    out["OsVersion"] = capo_workspaces.types.os_version._serialize_aws_json_1_1(
        value["os_version"]
    )
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    if "image_validation_mode" in value:
        import capo_workspaces.types.image_validation_mode

        out["ImageValidationMode"] = (
            capo_workspaces.types.image_validation_mode._serialize_aws_json_1_1(
                value["image_validation_mode"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ImportCustomWorkspaceImageRequest) -> dict:
    out: dict = {}
    out["ImageName"] = value["image_name"]
    out["ImageDescription"] = value["image_description"]
    import capo_workspaces.types.image_compute_type

    out["ComputeType"] = capo_workspaces.types.image_compute_type._serialize_cbor(
        value["compute_type"]
    )
    import capo_workspaces.types.custom_image_protocol

    out["Protocol"] = capo_workspaces.types.custom_image_protocol._serialize_cbor(
        value["protocol"]
    )
    import capo_workspaces.types.image_source_identifier

    out["ImageSource"] = capo_workspaces.types.image_source_identifier._serialize_cbor(
        value["image_source"]
    )
    out["InfrastructureConfigurationArn"] = value["infrastructure_configuration_arn"]
    import capo_workspaces.types.platform

    out["Platform"] = capo_workspaces.types.platform._serialize_cbor(value["platform"])
    import capo_workspaces.types.os_version

    out["OsVersion"] = capo_workspaces.types.os_version._serialize_cbor(
        value["os_version"]
    )
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list._serialize_cbor(value["tags"])
    if "image_validation_mode" in value:
        import capo_workspaces.types.image_validation_mode

        out["ImageValidationMode"] = (
            capo_workspaces.types.image_validation_mode._serialize_cbor(
                value["image_validation_mode"]
            )
        )
    return out

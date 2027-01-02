"""Generated from Smithy shape ``com.amazonaws.appstream#Image``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.applications
    import capo_appstream.types.appstream_agent_version
    import capo_appstream.types.arn
    import capo_appstream.types.boolean
    import capo_appstream.types.dynamic_app_providers_enabled
    import capo_appstream.types.image_permissions
    import capo_appstream.types.image_shared_with_others
    import capo_appstream.types.image_software_metadata
    import capo_appstream.types.image_state
    import capo_appstream.types.image_state_change_reason
    import capo_appstream.types.image_type
    import capo_appstream.types.latest_appstream_agent_version
    import capo_appstream.types.platform_type
    import capo_appstream.types.resource_errors
    import capo_appstream.types.string
    import capo_appstream.types.string_list
    import capo_appstream.types.timestamp
    import capo_appstream.types.visibility_type
    import capo_appstream.types.volume_config


class Image(TypedDict, closed=True):
    name: NotRequired["capo_appstream.types.string.String"]
    """<p>The name of the image.</p>"""
    arn: NotRequired["capo_appstream.types.arn.Arn"]
    """<p>The ARN of the image.</p>"""
    base_image_arn: NotRequired["capo_appstream.types.arn.Arn"]
    """<p>The ARN of the image from which this image was created.</p>"""
    display_name: NotRequired["capo_appstream.types.string.String"]
    """<p>The image name to display.</p>"""
    state: NotRequired["capo_appstream.types.image_state.ImageState"]
    """<p>The image starts in the <code>PENDING</code> state. If image creation succeeds, the state is <code>AVAILABLE</code>. If image creation fails, the state is <code>FAILED</code>.</p>"""
    visibility: NotRequired["capo_appstream.types.visibility_type.VisibilityType"]
    """<p>Indicates whether the image is public or private.</p>"""
    image_builder_supported: NotRequired["capo_appstream.types.boolean.Boolean"]
    """<p>Indicates whether an image builder can be launched from this image.</p>"""
    image_builder_name: NotRequired["capo_appstream.types.string.String"]
    """<p>The name of the image builder that was used to create the private image. If the image is shared, copied, or updated by using Managed Image Updates, this value is null.</p>"""
    platform: NotRequired["capo_appstream.types.platform_type.PlatformType"]
    """<p>The operating system platform of the image.</p>"""
    description: NotRequired["capo_appstream.types.string.String"]
    """<p>The description to display.</p>"""
    state_change_reason: NotRequired[
        "capo_appstream.types.image_state_change_reason.ImageStateChangeReason"
    ]
    """<p>The reason why the last state change occurred.</p>"""
    applications: NotRequired["capo_appstream.types.applications.Applications"]
    """<p>The applications associated with the image.</p>"""
    created_time: NotRequired["capo_appstream.types.timestamp.Timestamp"]
    """<p>The time the image was created.</p>"""
    public_base_image_released_date: NotRequired[
        "capo_appstream.types.timestamp.Timestamp"
    ]
    """<p>The release date of the public base image. For private images, this date is the release date of the base image from which the image was created.</p>"""
    appstream_agent_version: NotRequired[
        "capo_appstream.types.appstream_agent_version.AppstreamAgentVersion"
    ]
    """<p>The version of the WorkSpaces Applications agent to use for instances that are launched from this image. </p>"""
    image_permissions: NotRequired[
        "capo_appstream.types.image_permissions.ImagePermissions"
    ]
    """<p>The permissions to provide to the destination AWS account for the specified image.</p>"""
    root_volume_config: NotRequired["capo_appstream.types.volume_config.VolumeConfig"]
    """<p>The configuration of the root volume for the image, including the storage size in GB.</p>"""
    image_errors: NotRequired["capo_appstream.types.resource_errors.ResourceErrors"]
    """<p>Describes the errors that are returned when a new image can't be created.</p>"""
    latest_appstream_agent_version: NotRequired[
        "capo_appstream.types.latest_appstream_agent_version.LatestAppstreamAgentVersion"
    ]
    """<p>Indicates whether the image is using the latest WorkSpaces Applications agent version or not.</p>"""
    supported_instance_families: NotRequired[
        "capo_appstream.types.string_list.StringList"
    ]
    """<p>The supported instances families that determine which image a customer can use when the customer launches a fleet or image builder. The following instances families are supported:</p> <ul> <li> <p>General Purpose</p> </li> <li> <p>Compute Optimized</p> </li> <li> <p>Memory Optimized</p> </li> <li> <p>Graphics G4</p> </li> <li> <p>Graphics G5</p> </li> <li> <p>Graphics G6</p> </li> </ul>"""
    dynamic_app_providers_enabled: NotRequired[
        "capo_appstream.types.dynamic_app_providers_enabled.DynamicAppProvidersEnabled"
    ]
    """<p>Indicates whether dynamic app providers are enabled within an WorkSpaces Applications image or not.</p>"""
    image_shared_with_others: NotRequired[
        "capo_appstream.types.image_shared_with_others.ImageSharedWithOthers"
    ]
    """<p>Indicates whether the image is shared with another account ID.</p>"""
    image_type: NotRequired["capo_appstream.types.image_type.ImageType"]
    """<p>The type of the image. Images created through AMI import have type "custom", while WorkSpaces Applications provided images have type "native". Custom images support additional instance types including GeneralPurpose, MemoryOptimized, ComputeOptimized, and Accelerated instance families.</p>"""
    image_software_metadata: NotRequired[
        "capo_appstream.types.image_software_metadata.ImageSoftwareMetadata"
    ]
    """<p>The software metadata associated with the image.</p>"""
    managed_software_included: NotRequired["capo_appstream.types.boolean.Boolean"]
    """<p>Indicates whether the image includes license-included applications.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Image:
    out: Image = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("BaseImageArn") is not None:
        out["base_image_arn"] = data["BaseImageArn"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("State") is not None:
        import capo_appstream.types.image_state

        out["state"] = capo_appstream.types.image_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("Visibility") is not None:
        import capo_appstream.types.visibility_type

        out["visibility"] = (
            capo_appstream.types.visibility_type._deserialize_aws_json_1_1(
                data["Visibility"]
            )
        )
    if data.get("ImageBuilderSupported") is not None:
        out["image_builder_supported"] = data["ImageBuilderSupported"]
    if data.get("ImageBuilderName") is not None:
        out["image_builder_name"] = data["ImageBuilderName"]
    if data.get("Platform") is not None:
        import capo_appstream.types.platform_type

        out["platform"] = capo_appstream.types.platform_type._deserialize_aws_json_1_1(
            data["Platform"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("StateChangeReason") is not None:
        import capo_appstream.types.image_state_change_reason

        out["state_change_reason"] = (
            capo_appstream.types.image_state_change_reason._deserialize_aws_json_1_1(
                data["StateChangeReason"]
            )
        )
    if data.get("Applications") is not None:
        import capo_appstream.types.applications

        out["applications"] = (
            capo_appstream.types.applications._deserialize_aws_json_1_1(
                data["Applications"]
            )
        )
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedTime"]
        )
    if data.get("PublicBaseImageReleasedDate") is not None:
        import capo_appstream.types.timestamp

        out["public_base_image_released_date"] = (
            capo_appstream.types.timestamp._deserialize_aws_json_1_1(
                data["PublicBaseImageReleasedDate"]
            )
        )
    if data.get("AppstreamAgentVersion") is not None:
        out["appstream_agent_version"] = data["AppstreamAgentVersion"]
    if data.get("ImagePermissions") is not None:
        import capo_appstream.types.image_permissions

        out["image_permissions"] = (
            capo_appstream.types.image_permissions._deserialize_aws_json_1_1(
                data["ImagePermissions"]
            )
        )
    if data.get("RootVolumeConfig") is not None:
        import capo_appstream.types.volume_config

        out["root_volume_config"] = (
            capo_appstream.types.volume_config._deserialize_aws_json_1_1(
                data["RootVolumeConfig"]
            )
        )
    if data.get("ImageErrors") is not None:
        import capo_appstream.types.resource_errors

        out["image_errors"] = (
            capo_appstream.types.resource_errors._deserialize_aws_json_1_1(
                data["ImageErrors"]
            )
        )
    if data.get("LatestAppstreamAgentVersion") is not None:
        import capo_appstream.types.latest_appstream_agent_version

        out["latest_appstream_agent_version"] = (
            capo_appstream.types.latest_appstream_agent_version._deserialize_aws_json_1_1(
                data["LatestAppstreamAgentVersion"]
            )
        )
    if data.get("SupportedInstanceFamilies") is not None:
        import capo_appstream.types.string_list

        out["supported_instance_families"] = (
            capo_appstream.types.string_list._deserialize_aws_json_1_1(
                data["SupportedInstanceFamilies"]
            )
        )
    if data.get("DynamicAppProvidersEnabled") is not None:
        import capo_appstream.types.dynamic_app_providers_enabled

        out["dynamic_app_providers_enabled"] = (
            capo_appstream.types.dynamic_app_providers_enabled._deserialize_aws_json_1_1(
                data["DynamicAppProvidersEnabled"]
            )
        )
    if data.get("ImageSharedWithOthers") is not None:
        import capo_appstream.types.image_shared_with_others

        out["image_shared_with_others"] = (
            capo_appstream.types.image_shared_with_others._deserialize_aws_json_1_1(
                data["ImageSharedWithOthers"]
            )
        )
    if data.get("ImageType") is not None:
        import capo_appstream.types.image_type

        out["image_type"] = capo_appstream.types.image_type._deserialize_aws_json_1_1(
            data["ImageType"]
        )
    if data.get("ImageSoftwareMetadata") is not None:
        import capo_appstream.types.image_software_metadata

        out["image_software_metadata"] = (
            capo_appstream.types.image_software_metadata._deserialize_aws_json_1_1(
                data["ImageSoftwareMetadata"]
            )
        )
    if data.get("ManagedSoftwareIncluded") is not None:
        out["managed_software_included"] = data["ManagedSoftwareIncluded"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Image:
    out: Image = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("BaseImageArn") is not None:
        out["base_image_arn"] = data["BaseImageArn"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("State") is not None:
        import capo_appstream.types.image_state

        out["state"] = capo_appstream.types.image_state._deserialize_cbor(data["State"])
    if data.get("Visibility") is not None:
        import capo_appstream.types.visibility_type

        out["visibility"] = capo_appstream.types.visibility_type._deserialize_cbor(
            data["Visibility"]
        )
    if data.get("ImageBuilderSupported") is not None:
        out["image_builder_supported"] = data["ImageBuilderSupported"]
    if data.get("ImageBuilderName") is not None:
        out["image_builder_name"] = data["ImageBuilderName"]
    if data.get("Platform") is not None:
        import capo_appstream.types.platform_type

        out["platform"] = capo_appstream.types.platform_type._deserialize_cbor(
            data["Platform"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("StateChangeReason") is not None:
        import capo_appstream.types.image_state_change_reason

        out["state_change_reason"] = (
            capo_appstream.types.image_state_change_reason._deserialize_cbor(
                data["StateChangeReason"]
            )
        )
    if data.get("Applications") is not None:
        import capo_appstream.types.applications

        out["applications"] = capo_appstream.types.applications._deserialize_cbor(
            data["Applications"]
        )
    if data.get("CreatedTime") is not None:
        import capo_appstream.types.timestamp

        out["created_time"] = capo_appstream.types.timestamp._deserialize_cbor(
            data["CreatedTime"]
        )
    if data.get("PublicBaseImageReleasedDate") is not None:
        import capo_appstream.types.timestamp

        out["public_base_image_released_date"] = (
            capo_appstream.types.timestamp._deserialize_cbor(
                data["PublicBaseImageReleasedDate"]
            )
        )
    if data.get("AppstreamAgentVersion") is not None:
        out["appstream_agent_version"] = data["AppstreamAgentVersion"]
    if data.get("ImagePermissions") is not None:
        import capo_appstream.types.image_permissions

        out["image_permissions"] = (
            capo_appstream.types.image_permissions._deserialize_cbor(
                data["ImagePermissions"]
            )
        )
    if data.get("RootVolumeConfig") is not None:
        import capo_appstream.types.volume_config

        out["root_volume_config"] = (
            capo_appstream.types.volume_config._deserialize_cbor(
                data["RootVolumeConfig"]
            )
        )
    if data.get("ImageErrors") is not None:
        import capo_appstream.types.resource_errors

        out["image_errors"] = capo_appstream.types.resource_errors._deserialize_cbor(
            data["ImageErrors"]
        )
    if data.get("LatestAppstreamAgentVersion") is not None:
        import capo_appstream.types.latest_appstream_agent_version

        out["latest_appstream_agent_version"] = (
            capo_appstream.types.latest_appstream_agent_version._deserialize_cbor(
                data["LatestAppstreamAgentVersion"]
            )
        )
    if data.get("SupportedInstanceFamilies") is not None:
        import capo_appstream.types.string_list

        out["supported_instance_families"] = (
            capo_appstream.types.string_list._deserialize_cbor(
                data["SupportedInstanceFamilies"]
            )
        )
    if data.get("DynamicAppProvidersEnabled") is not None:
        import capo_appstream.types.dynamic_app_providers_enabled

        out["dynamic_app_providers_enabled"] = (
            capo_appstream.types.dynamic_app_providers_enabled._deserialize_cbor(
                data["DynamicAppProvidersEnabled"]
            )
        )
    if data.get("ImageSharedWithOthers") is not None:
        import capo_appstream.types.image_shared_with_others

        out["image_shared_with_others"] = (
            capo_appstream.types.image_shared_with_others._deserialize_cbor(
                data["ImageSharedWithOthers"]
            )
        )
    if data.get("ImageType") is not None:
        import capo_appstream.types.image_type

        out["image_type"] = capo_appstream.types.image_type._deserialize_cbor(
            data["ImageType"]
        )
    if data.get("ImageSoftwareMetadata") is not None:
        import capo_appstream.types.image_software_metadata

        out["image_software_metadata"] = (
            capo_appstream.types.image_software_metadata._deserialize_cbor(
                data["ImageSoftwareMetadata"]
            )
        )
    if data.get("ManagedSoftwareIncluded") is not None:
        out["managed_software_included"] = data["ManagedSoftwareIncluded"]
    return out

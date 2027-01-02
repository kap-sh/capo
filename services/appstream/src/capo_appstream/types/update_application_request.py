"""Generated from Smithy shape ``com.amazonaws.appstream#UpdateApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.app_block_arn
    import capo_appstream.types.application_attributes
    import capo_appstream.types.description
    import capo_appstream.types.display_name
    import capo_appstream.types.name
    import capo_appstream.types.s3_location
    import capo_appstream.types.string


class UpdateApplicationRequest(TypedDict, closed=True):
    name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the application. This name is visible to users when display name is not specified.</p>"""
    display_name: NotRequired["capo_appstream.types.display_name.DisplayName"]
    """<p>The display name of the application. This name is visible to users in the application catalog.</p>"""
    description: NotRequired["capo_appstream.types.description.Description"]
    """<p>The description of the application.</p>"""
    icon_s3_location: NotRequired["capo_appstream.types.s3_location.S3Location"]
    """<p>The icon S3 location of the application.</p>"""
    launch_path: NotRequired["capo_appstream.types.string.String"]
    """<p>The launch path of the application.</p>"""
    working_directory: NotRequired["capo_appstream.types.string.String"]
    """<p>The working directory of the application.</p>"""
    launch_parameters: NotRequired["capo_appstream.types.string.String"]
    """<p>The launch parameters of the application.</p>"""
    app_block_arn: NotRequired["capo_appstream.types.app_block_arn.AppBlockArn"]
    """<p>The ARN of the app block.</p>"""
    attributes_to_delete: NotRequired[
        "capo_appstream.types.application_attributes.ApplicationAttributes"
    ]
    """<p>The attributes to delete for an application.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateApplicationRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "icon_s3_location" in value:
        import capo_appstream.types.s3_location

        out["IconS3Location"] = (
            capo_appstream.types.s3_location._serialize_aws_json_1_1(
                value["icon_s3_location"]
            )
        )
    if "launch_path" in value:
        out["LaunchPath"] = value["launch_path"]
    if "working_directory" in value:
        out["WorkingDirectory"] = value["working_directory"]
    if "launch_parameters" in value:
        out["LaunchParameters"] = value["launch_parameters"]
    if "app_block_arn" in value:
        out["AppBlockArn"] = value["app_block_arn"]
    if "attributes_to_delete" in value:
        import capo_appstream.types.application_attributes

        out["AttributesToDelete"] = (
            capo_appstream.types.application_attributes._serialize_aws_json_1_1(
                value["attributes_to_delete"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateApplicationRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "icon_s3_location" in value:
        import capo_appstream.types.s3_location

        out["IconS3Location"] = capo_appstream.types.s3_location._serialize_cbor(
            value["icon_s3_location"]
        )
    if "launch_path" in value:
        out["LaunchPath"] = value["launch_path"]
    if "working_directory" in value:
        out["WorkingDirectory"] = value["working_directory"]
    if "launch_parameters" in value:
        out["LaunchParameters"] = value["launch_parameters"]
    if "app_block_arn" in value:
        out["AppBlockArn"] = value["app_block_arn"]
    if "attributes_to_delete" in value:
        import capo_appstream.types.application_attributes

        out["AttributesToDelete"] = (
            capo_appstream.types.application_attributes._serialize_cbor(
                value["attributes_to_delete"]
            )
        )
    return out

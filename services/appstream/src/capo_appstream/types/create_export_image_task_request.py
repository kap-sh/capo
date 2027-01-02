"""Generated from Smithy shape ``com.amazonaws.appstream#CreateExportImageTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.ami_name
    import capo_appstream.types.arn
    import capo_appstream.types.description
    import capo_appstream.types.name
    import capo_appstream.types.tags


class CreateExportImageTaskRequest(TypedDict, closed=True):
    image_name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the WorkSpaces Applications image to export. The image must be in an available state and owned by your account.</p>"""
    ami_name: NotRequired["capo_appstream.types.ami_name.AmiName"]
    """<p>The name for the exported EC2 AMI. This is a required field that must be unique within your account and region.</p>"""
    iam_role_arn: NotRequired["capo_appstream.types.arn.Arn"]
    """<p>The ARN of the IAM role that allows WorkSpaces Applications to create the AMI. The role must have permissions to copy images, describe images, and create tags, with a trust relationship allowing appstream.amazonaws.com to assume the role.</p>"""
    tag_specifications: NotRequired["capo_appstream.types.tags.Tags"]
    """<p>The tags to apply to the exported AMI. These tags help you organize and manage your EC2 AMIs.</p>"""
    ami_description: NotRequired["capo_appstream.types.description.Description"]
    """<p>An optional description for the exported AMI. This description will be applied to the resulting EC2 AMI.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateExportImageTaskRequest) -> dict:
    out: dict = {}
    if "image_name" in value:
        out["ImageName"] = value["image_name"]
    if "ami_name" in value:
        out["AmiName"] = value["ami_name"]
    if "iam_role_arn" in value:
        out["IamRoleArn"] = value["iam_role_arn"]
    if "tag_specifications" in value:
        import capo_appstream.types.tags

        out["TagSpecifications"] = capo_appstream.types.tags._serialize_aws_json_1_1(
            value["tag_specifications"]
        )
    if "ami_description" in value:
        out["AmiDescription"] = value["ami_description"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateExportImageTaskRequest) -> dict:
    out: dict = {}
    if "image_name" in value:
        out["ImageName"] = value["image_name"]
    if "ami_name" in value:
        out["AmiName"] = value["ami_name"]
    if "iam_role_arn" in value:
        out["IamRoleArn"] = value["iam_role_arn"]
    if "tag_specifications" in value:
        import capo_appstream.types.tags

        out["TagSpecifications"] = capo_appstream.types.tags._serialize_cbor(
            value["tag_specifications"]
        )
    if "ami_description" in value:
        out["AmiDescription"] = value["ami_description"]
    return out

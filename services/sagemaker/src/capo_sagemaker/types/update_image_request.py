"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateImageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.image_delete_property_list
    import capo_sagemaker.types.image_description
    import capo_sagemaker.types.image_display_name
    import capo_sagemaker.types.image_name
    import capo_sagemaker.types.role_arn


class UpdateImageRequest(TypedDict, closed=True):
    delete_properties: NotRequired[
        "capo_sagemaker.types.image_delete_property_list.ImageDeletePropertyList"
    ]
    """<p>A list of properties to delete. Only the <code>Description</code> and <code>DisplayName</code> properties can be deleted.</p>"""
    description: NotRequired["capo_sagemaker.types.image_description.ImageDescription"]
    """<p>The new description for the image.</p>"""
    display_name: NotRequired[
        "capo_sagemaker.types.image_display_name.ImageDisplayName"
    ]
    """<p>The new display name for the image.</p>"""
    image_name: NotRequired["capo_sagemaker.types.image_name.ImageName"]
    """<p>The name of the image to update.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The new ARN for the IAM role that enables Amazon SageMaker AI to perform tasks on your behalf.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateImageRequest) -> dict:
    out: dict = {}
    if "delete_properties" in value:
        import capo_sagemaker.types.image_delete_property_list

        out["DeleteProperties"] = (
            capo_sagemaker.types.image_delete_property_list._serialize_aws_json_1_1(
                value["delete_properties"]
            )
        )
    if "description" in value:
        out["Description"] = value["description"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    if "image_name" in value:
        out["ImageName"] = value["image_name"]
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    return out

"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#Attachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.attachment_name
    import capo_global_accelerator.types.generic_string
    import capo_global_accelerator.types.principals
    import capo_global_accelerator.types.resources
    import capo_global_accelerator.types.timestamp


class Attachment(TypedDict, closed=True):
    attachment_arn: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The Amazon Resource Name (ARN) of the cross-account attachment.</p>"""
    name: NotRequired["capo_global_accelerator.types.attachment_name.AttachmentName"]
    """<p>The name of the cross-account attachment.</p>"""
    principals: NotRequired["capo_global_accelerator.types.principals.Principals"]
    """<p>The principals included in the cross-account attachment.</p>"""
    resources: NotRequired["capo_global_accelerator.types.resources.Resources"]
    """<p>The resources included in the cross-account attachment.</p>"""
    last_modified_time: NotRequired["capo_global_accelerator.types.timestamp.Timestamp"]
    """<p>The date and time that the cross-account attachment was last modified.</p>"""
    created_time: NotRequired["capo_global_accelerator.types.timestamp.Timestamp"]
    """<p>The date and time that the cross-account attachment was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Attachment:
    out: Attachment = {}  # type: ignore[typeddict-item]
    if data.get("AttachmentArn") is not None:
        out["attachment_arn"] = data["AttachmentArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Principals") is not None:
        import capo_global_accelerator.types.principals

        out["principals"] = (
            capo_global_accelerator.types.principals._deserialize_aws_json_1_1(
                data["Principals"]
            )
        )
    if data.get("Resources") is not None:
        import capo_global_accelerator.types.resources

        out["resources"] = (
            capo_global_accelerator.types.resources._deserialize_aws_json_1_1(
                data["Resources"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_global_accelerator.types.timestamp

        out["last_modified_time"] = (
            capo_global_accelerator.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("CreatedTime") is not None:
        import capo_global_accelerator.types.timestamp

        out["created_time"] = (
            capo_global_accelerator.types.timestamp._deserialize_aws_json_1_1(
                data["CreatedTime"]
            )
        )
    return out

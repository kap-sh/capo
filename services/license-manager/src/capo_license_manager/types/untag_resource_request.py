"""Generated from Smithy shape ``com.amazonaws.licensemanager#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.string
    import capo_license_manager.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_license_manager.types.string.String"
    """<p>Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: "capo_license_manager.types.tag_key_list.TagKeyList"
    """<p>Keys identifying the tags to remove.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_license_manager.types.tag_key_list

    out["TagKeys"] = capo_license_manager.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out

"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.arn
    import capo_bcm_data_exports.types.resource_tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_bcm_data_exports.types.arn.Arn"
    """<p>The unique identifier for the resource.</p>"""
    resource_tag_keys: (
        "capo_bcm_data_exports.types.resource_tag_key_list.ResourceTagKeyList"
    )
    """<p>The tag keys that are associated with the resource ARN.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_bcm_data_exports.types.resource_tag_key_list

    out["ResourceTagKeys"] = (
        capo_bcm_data_exports.types.resource_tag_key_list._serialize_aws_json_1_1(
            value["resource_tag_keys"]
        )
    )
    return out

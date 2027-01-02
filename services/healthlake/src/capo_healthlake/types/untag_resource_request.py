"""Generated from Smithy shape ``com.amazonaws.healthlake#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.amazon_resource_name
    import capo_healthlake.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_healthlake.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the data store from which tags are being removed.</p>"""
    tag_keys: "capo_healthlake.types.tag_key_list.TagKeyList"
    """<p>The keys for the tags to be removed from the data store.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_healthlake.types.tag_key_list

    out["TagKeys"] = capo_healthlake.types.tag_key_list._serialize_aws_json_1_0(
        value["tag_keys"]
    )
    return out

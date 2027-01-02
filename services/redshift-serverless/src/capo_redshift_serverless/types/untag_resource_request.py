"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.amazon_resource_name
    import capo_redshift_serverless.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_redshift_serverless.types.amazon_resource_name.AmazonResourceName"
    )
    """<p>The Amazon Resource Name (ARN) of the resource to remove tags from.</p>"""
    tag_keys: "capo_redshift_serverless.types.tag_key_list.TagKeyList"
    """<p>The tag or set of tags to remove from the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_redshift_serverless.types.tag_key_list

    out["tagKeys"] = (
        capo_redshift_serverless.types.tag_key_list._serialize_aws_json_1_1(
            value["tag_keys"]
        )
    )
    return out

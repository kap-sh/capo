"""Generated from Smithy shape ``com.amazonaws.fsx#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.resource_arn
    import capo_fsx.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: NotRequired["capo_fsx.types.resource_arn.ResourceARN"]
    """<p>The ARN of the Amazon FSx resource to untag.</p>"""
    tag_keys: NotRequired["capo_fsx.types.tag_keys.TagKeys"]
    """<p>A list of keys of tags on the resource to untag. In case the tag key doesn't exist, the call will still succeed to be idempotent.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "tag_keys" in value:
        import capo_fsx.types.tag_keys

        out["TagKeys"] = capo_fsx.types.tag_keys._serialize_aws_json_1_1(
            value["tag_keys"]
        )
    return out

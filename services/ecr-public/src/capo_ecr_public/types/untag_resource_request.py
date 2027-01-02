"""Generated from Smithy shape ``com.amazonaws.ecrpublic#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.arn
    import capo_ecr_public.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_ecr_public.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource to delete tags from. Currently, the supported resource is an Amazon ECR Public repository.</p>"""
    tag_keys: "capo_ecr_public.types.tag_key_list.TagKeyList"
    """<p>The keys of the tags to be removed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_ecr_public.types.tag_key_list

    out["tagKeys"] = capo_ecr_public.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out

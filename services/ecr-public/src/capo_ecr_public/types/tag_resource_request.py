"""Generated from Smithy shape ``com.amazonaws.ecrpublic#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.arn
    import capo_ecr_public.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_ecr_public.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource to add tags to. Currently, the supported resource is an Amazon ECR Public repository.</p>"""
    tags: "capo_ecr_public.types.tag_list.TagList"
    """<p>The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_ecr_public.types.tag_list

    out["tags"] = capo_ecr_public.types.tag_list._serialize_aws_json_1_1(value["tags"])
    return out

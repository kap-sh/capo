"""Generated from Smithy shape ``com.amazonaws.codecommit#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.resource_arn
    import capo_codecommit.types.tags_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_codecommit.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to which you want to add or update tags.</p>"""
    tags: "capo_codecommit.types.tags_map.TagsMap"
    """<p>The key-value pair to use when tagging this repository.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_codecommit.types.tags_map

    out["tags"] = capo_codecommit.types.tags_map._serialize_aws_json_1_1(value["tags"])
    return out

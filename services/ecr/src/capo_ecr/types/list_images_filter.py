"""Generated from Smithy shape ``com.amazonaws.ecr#ListImagesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_status_filter
    import capo_ecr.types.tag_status


class ListImagesFilter(TypedDict, closed=True):
    tag_status: NotRequired["capo_ecr.types.tag_status.TagStatus"]
    """<p>The tag status with which to filter your <a>ListImages</a> results.</p>"""
    image_status: NotRequired["capo_ecr.types.image_status_filter.ImageStatusFilter"]
    """<p>The image status with which to filter your <a>ListImages</a> results. Valid values are <code>ACTIVE</code>, <code>ARCHIVED</code>, and <code>ACTIVATING</code>. If not specified, only images with <code>ACTIVE</code> status are returned.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListImagesFilter) -> dict:
    out: dict = {}
    if "tag_status" in value:
        import capo_ecr.types.tag_status

        out["tagStatus"] = capo_ecr.types.tag_status._serialize_aws_json_1_1(
            value["tag_status"]
        )
    if "image_status" in value:
        import capo_ecr.types.image_status_filter

        out["imageStatus"] = capo_ecr.types.image_status_filter._serialize_aws_json_1_1(
            value["image_status"]
        )
    return out

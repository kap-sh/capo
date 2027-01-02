"""Generated from Smithy shape ``com.amazonaws.ecr#LifecyclePolicyPreviewFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.tag_status


class LifecyclePolicyPreviewFilter(TypedDict, closed=True):
    tag_status: NotRequired["capo_ecr.types.tag_status.TagStatus"]
    """<p>The tag status of the image.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LifecyclePolicyPreviewFilter) -> dict:
    out: dict = {}
    if "tag_status" in value:
        import capo_ecr.types.tag_status

        out["tagStatus"] = capo_ecr.types.tag_status._serialize_aws_json_1_1(
            value["tag_status"]
        )
    return out

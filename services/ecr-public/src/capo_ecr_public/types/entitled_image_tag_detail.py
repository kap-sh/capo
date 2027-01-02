"""Generated from Smithy shape ``com.amazonaws.ecrpublic#EntitledImageTagDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.creation_timestamp
    import capo_ecr_public.types.image_tag
    import capo_ecr_public.types.referenced_image_detail


class EntitledImageTagDetail(TypedDict, closed=True):
    image_tag: NotRequired["capo_ecr_public.types.image_tag.ImageTag"]
    """<p>The tag that's associated with the image.</p>"""
    created_at: NotRequired[
        "capo_ecr_public.types.creation_timestamp.CreationTimestamp"
    ]
    """<p>The time stamp that indicates when the image tag was created.</p>"""
    image_detail: NotRequired[
        "capo_ecr_public.types.referenced_image_detail.ReferencedImageDetail"
    ]
    """<p>An object that describes the details of the image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EntitledImageTagDetail:
    out: EntitledImageTagDetail = {}  # type: ignore[typeddict-item]
    if data.get("imageTag") is not None:
        out["image_tag"] = data["imageTag"]
    if data.get("createdAt") is not None:
        import capo_ecr_public.types.creation_timestamp

        out["created_at"] = (
            capo_ecr_public.types.creation_timestamp._deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    if data.get("imageDetail") is not None:
        import capo_ecr_public.types.referenced_image_detail

        out["image_detail"] = (
            capo_ecr_public.types.referenced_image_detail._deserialize_aws_json_1_1(
                data["imageDetail"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.omics#ImageDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.task_image_digest
    import capo_omics.types.uri


class ImageDetails(TypedDict, closed=True):
    image: NotRequired["capo_omics.types.uri.Uri"]
    """<p>The URI of the container image.</p>"""
    image_digest: NotRequired["capo_omics.types.task_image_digest.TaskImageDigest"]
    """<p>The container image digest. If the image URI was transformed, this will be the digest of the container image referenced by the transformed URI.</p>"""
    source_image: NotRequired["capo_omics.types.uri.Uri"]
    """<p>URI of the source registry. If the URI is from a third-party registry, Amazon Web Services HealthOmics transforms the URI to the corresponding ECR path, using the pull-through cache mapping rules.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImageDetails:
    out: ImageDetails = {}  # type: ignore[typeddict-item]
    if data.get("image") is not None:
        out["image"] = data["image"]
    if data.get("imageDigest") is not None:
        out["image_digest"] = data["imageDigest"]
    if data.get("sourceImage") is not None:
        out["source_image"] = data["sourceImage"]
    return out

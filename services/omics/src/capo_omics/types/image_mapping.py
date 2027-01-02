"""Generated from Smithy shape ``com.amazonaws.omics#ImageMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.uri


class ImageMapping(TypedDict, closed=True):
    source_image: NotRequired["capo_omics.types.uri.Uri"]
    """<p>Specifies the URI of the source image in the upstream registry.</p>"""
    destination_image: NotRequired["capo_omics.types.uri.Uri"]
    """<p>Specifies the URI of the corresponding image in the private ECR registry.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImageMapping) -> dict:
    out: dict = {}
    if "source_image" in value:
        out["sourceImage"] = value["source_image"]
    if "destination_image" in value:
        out["destinationImage"] = value["destination_image"]
    return out


def _deserialize_json(data: dict) -> ImageMapping:
    out: ImageMapping = {}  # type: ignore[typeddict-item]
    if data.get("sourceImage") is not None:
        out["source_image"] = data["sourceImage"]
    if data.get("destinationImage") is not None:
        out["destination_image"] = data["destinationImage"]
    return out

"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteImageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_build_version_arn


class DeleteImageRequest(TypedDict, closed=True):
    image_build_version_arn: (
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    )
    """<p>The Amazon Resource Name (ARN) of the Image Builder image resource to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteImageRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteImageRequest:
    out: DeleteImageRequest = {}  # type: ignore[typeddict-item]
    if data.get("imageBuildVersionArn") is not None:
        out["image_build_version_arn"] = data["imageBuildVersionArn"]
    else:
        out["image_build_version_arn"] = ""
    return out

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
def _serialize_json(value: DeleteImageRequest) -> dict:
    out: dict = {}
    return out

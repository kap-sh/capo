"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LatestVersionReferences``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_builder_arn


class LatestVersionReferences(TypedDict, closed=True):
    latest_version_arn: NotRequired[
        "capo_imagebuilder.types.image_builder_arn.ImageBuilderArn"
    ]
    """<p>The latest version Amazon Resource Name (ARN) of the Image Builder resource.</p>"""
    latest_major_version_arn: NotRequired[
        "capo_imagebuilder.types.image_builder_arn.ImageBuilderArn"
    ]
    """<p>The latest version Amazon Resource Name (ARN) with the same <code>major</code> version of the Image Builder resource.</p>"""
    latest_minor_version_arn: NotRequired[
        "capo_imagebuilder.types.image_builder_arn.ImageBuilderArn"
    ]
    """<p>The latest version Amazon Resource Name (ARN) with the same <code>minor</code> version of the Image Builder resource.</p>"""
    latest_patch_version_arn: NotRequired[
        "capo_imagebuilder.types.image_builder_arn.ImageBuilderArn"
    ]
    """<p>The latest version Amazon Resource Name (ARN) with the same <code>patch</code> version of the Image Builder resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LatestVersionReferences:
    out: LatestVersionReferences = {}  # type: ignore[typeddict-item]
    if data.get("latestVersionArn") is not None:
        out["latest_version_arn"] = data["latestVersionArn"]
    if data.get("latestMajorVersionArn") is not None:
        out["latest_major_version_arn"] = data["latestMajorVersionArn"]
    if data.get("latestMinorVersionArn") is not None:
        out["latest_minor_version_arn"] = data["latestMinorVersionArn"]
    if data.get("latestPatchVersionArn") is not None:
        out["latest_patch_version_arn"] = data["latestPatchVersionArn"]
    return out

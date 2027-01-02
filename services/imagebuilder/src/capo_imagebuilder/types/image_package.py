"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ImagePackage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string


class ImagePackage(TypedDict, closed=True):
    package_name: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The name of the package that's reported to the operating system package manager.</p>"""
    package_version: NotRequired[
        "capo_imagebuilder.types.non_empty_string.NonEmptyString"
    ]
    """<p>The version of the package that's reported to the operating system package manager.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImagePackage:
    out: ImagePackage = {}  # type: ignore[typeddict-item]
    if data.get("packageName") is not None:
        out["package_name"] = data["packageName"]
    if data.get("packageVersion") is not None:
        out["package_version"] = data["packageVersion"]
    return out

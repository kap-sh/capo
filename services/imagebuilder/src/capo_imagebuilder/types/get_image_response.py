"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetImageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image
    import capo_imagebuilder.types.latest_version_references
    import capo_imagebuilder.types.non_empty_string


class GetImageResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    image: NotRequired["capo_imagebuilder.types.image.Image"]
    """<p>The image object.</p>"""
    latest_version_references: NotRequired[
        "capo_imagebuilder.types.latest_version_references.LatestVersionReferences"
    ]
    """<p>A set of wildcard version ARNs that always reference the latest version of the resource. ARNs are included for the latest version overall, and for the latest versions within the same major, minor, and patch levels.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImageResponse:
    out: GetImageResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("image") is not None:
        import capo_imagebuilder.types.image

        out["image"] = capo_imagebuilder.types.image._deserialize_json(data["image"])
    if data.get("latestVersionReferences") is not None:
        import capo_imagebuilder.types.latest_version_references

        out["latest_version_references"] = (
            capo_imagebuilder.types.latest_version_references._deserialize_json(
                data["latestVersionReferences"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DescribeFlowSourceThumbnailResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.thumbnail_details


class DescribeFlowSourceThumbnailResponse(TypedDict, closed=True):
    thumbnail_details: NotRequired[
        "capo_mediaconnect.types.thumbnail_details.ThumbnailDetails"
    ]
    """<p>The details of the thumbnail, including thumbnail base64 string, timecode and the time when thumbnail was generated. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeFlowSourceThumbnailResponse:
    out: DescribeFlowSourceThumbnailResponse = {}  # type: ignore[typeddict-item]
    if data.get("thumbnailDetails") is not None:
        import capo_mediaconnect.types.thumbnail_details

        out["thumbnail_details"] = (
            capo_mediaconnect.types.thumbnail_details._deserialize_json(
                data["thumbnailDetails"]
            )
        )
    return out

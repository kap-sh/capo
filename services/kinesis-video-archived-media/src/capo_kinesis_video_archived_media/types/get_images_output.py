"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#GetImagesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.images
    import capo_kinesis_video_archived_media.types.next_token


class GetImagesOutput(TypedDict, closed=True):
    images: NotRequired["capo_kinesis_video_archived_media.types.images.Images"]
    """<p>The list of images generated from the video stream. If there is no media available for the given timestamp, the <code>NO_MEDIA</code> error will be listed in the output. If an error occurs while the image is being generated, the <code>MEDIA_ERROR</code> will be listed in the output as the cause of the missing image. </p>"""
    next_token: NotRequired[
        "capo_kinesis_video_archived_media.types.next_token.NextToken"
    ]
    """<p>The encrypted token that was used in the request to get more images.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImagesOutput:
    out: GetImagesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Images") is not None:
        import capo_kinesis_video_archived_media.types.images

        out["images"] = (
            capo_kinesis_video_archived_media.types.images._deserialize_json(
                data["Images"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

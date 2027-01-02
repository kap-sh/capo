"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ThumbnailDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mediaconnect.types.__list_of_message_detail


class ThumbnailDetails(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The ARN of the flow that DescribeFlowSourceThumbnail was performed on.</p>"""
    thumbnail: NotRequired["str"]
    """<p>Thumbnail Base64 string. </p>"""
    thumbnail_messages: NotRequired[
        "capo_mediaconnect.types.__list_of_message_detail.__listOfMessageDetail"
    ]
    """<p> Status code and messages about the flow source thumbnail.</p>"""
    timecode: NotRequired["str"]
    """<p> Timecode of thumbnail.</p>"""
    timestamp: NotRequired["datetime.datetime"]
    """<p> The timestamp of when thumbnail was generated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThumbnailDetails:
    out: ThumbnailDetails = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("thumbnail") is not None:
        out["thumbnail"] = data["thumbnail"]
    if data.get("thumbnailMessages") is not None:
        import capo_mediaconnect.types.__list_of_message_detail

        out["thumbnail_messages"] = (
            capo_mediaconnect.types.__list_of_message_detail._deserialize_json(
                data["thumbnailMessages"]
            )
        )
    if data.get("timecode") is not None:
        out["timecode"] = data["timecode"]
    if data.get("timestamp") is not None:
        import datetime

        out["timestamp"] = datetime.datetime.fromisoformat(
            data["timestamp"].replace("Z", "+00:00")
        )
    return out

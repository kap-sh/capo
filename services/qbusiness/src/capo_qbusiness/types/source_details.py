"""Generated from Smithy shape ``com.amazonaws.qbusiness#SourceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qbusiness.errors import DeserializationError
from capo_qbusiness.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qbusiness.types.audio_source_details
    import capo_qbusiness.types.image_source_details
    import capo_qbusiness.types.video_source_details


class SourceDetailsImageSourceDetailsMember(TypedDict, closed=True):
    imageSourceDetails: "capo_qbusiness.types.image_source_details.ImageSourceDetails"


class SourceDetailsAudioSourceDetailsMember(TypedDict, closed=True):
    audioSourceDetails: "capo_qbusiness.types.audio_source_details.AudioSourceDetails"


class SourceDetailsVideoSourceDetailsMember(TypedDict, closed=True):
    videoSourceDetails: "capo_qbusiness.types.video_source_details.VideoSourceDetails"


SourceDetails: TypeAlias = (
    SourceDetailsImageSourceDetailsMember
    | SourceDetailsAudioSourceDetailsMember
    | SourceDetailsVideoSourceDetailsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceDetails:
    if data.get("imageSourceDetails") is not None:
        import capo_qbusiness.types.image_source_details

        return {
            "imageSourceDetails": capo_qbusiness.types.image_source_details._deserialize_json(
                data["imageSourceDetails"]
            )
        }
    elif data.get("audioSourceDetails") is not None:
        import capo_qbusiness.types.audio_source_details

        return {
            "audioSourceDetails": capo_qbusiness.types.audio_source_details._deserialize_json(
                data["audioSourceDetails"]
            )
        }
    elif data.get("videoSourceDetails") is not None:
        import capo_qbusiness.types.video_source_details

        return {
            "videoSourceDetails": capo_qbusiness.types.video_source_details._deserialize_json(
                data["videoSourceDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SourceDetails: no recognized variant key")

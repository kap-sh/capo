"""Generated from Smithy shape ``com.amazonaws.medialive#ReservationResourceSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.channel_class
    import capo_medialive.types.reservation_codec
    import capo_medialive.types.reservation_maximum_bitrate
    import capo_medialive.types.reservation_maximum_framerate
    import capo_medialive.types.reservation_resolution
    import capo_medialive.types.reservation_resource_type
    import capo_medialive.types.reservation_special_feature
    import capo_medialive.types.reservation_video_quality


class ReservationResourceSpecification(TypedDict, closed=True):
    channel_class: NotRequired["capo_medialive.types.channel_class.ChannelClass"]
    """Channel class, e.g. 'STANDARD'"""
    codec: NotRequired["capo_medialive.types.reservation_codec.ReservationCodec"]
    """Codec, e.g. 'AVC'"""
    maximum_bitrate: NotRequired[
        "capo_medialive.types.reservation_maximum_bitrate.ReservationMaximumBitrate"
    ]
    """Maximum bitrate, e.g. 'MAX_20_MBPS'"""
    maximum_framerate: NotRequired[
        "capo_medialive.types.reservation_maximum_framerate.ReservationMaximumFramerate"
    ]
    """Maximum framerate, e.g. 'MAX_30_FPS' (Outputs only)"""
    resolution: NotRequired[
        "capo_medialive.types.reservation_resolution.ReservationResolution"
    ]
    """Resolution, e.g. 'HD'"""
    resource_type: NotRequired[
        "capo_medialive.types.reservation_resource_type.ReservationResourceType"
    ]
    """Resource type, 'INPUT', 'OUTPUT', 'MULTIPLEX', or 'CHANNEL'"""
    special_feature: NotRequired[
        "capo_medialive.types.reservation_special_feature.ReservationSpecialFeature"
    ]
    """Special feature, e.g. 'AUDIO_NORMALIZATION' (Channels only)"""
    video_quality: NotRequired[
        "capo_medialive.types.reservation_video_quality.ReservationVideoQuality"
    ]
    """Video quality, e.g. 'STANDARD' (Outputs only)"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReservationResourceSpecification:
    out: ReservationResourceSpecification = {}  # type: ignore[typeddict-item]
    if data.get("channelClass") is not None:
        import capo_medialive.types.channel_class

        out["channel_class"] = capo_medialive.types.channel_class._deserialize_json(
            data["channelClass"]
        )
    if data.get("codec") is not None:
        import capo_medialive.types.reservation_codec

        out["codec"] = capo_medialive.types.reservation_codec._deserialize_json(
            data["codec"]
        )
    if data.get("maximumBitrate") is not None:
        import capo_medialive.types.reservation_maximum_bitrate

        out["maximum_bitrate"] = (
            capo_medialive.types.reservation_maximum_bitrate._deserialize_json(
                data["maximumBitrate"]
            )
        )
    if data.get("maximumFramerate") is not None:
        import capo_medialive.types.reservation_maximum_framerate

        out["maximum_framerate"] = (
            capo_medialive.types.reservation_maximum_framerate._deserialize_json(
                data["maximumFramerate"]
            )
        )
    if data.get("resolution") is not None:
        import capo_medialive.types.reservation_resolution

        out["resolution"] = (
            capo_medialive.types.reservation_resolution._deserialize_json(
                data["resolution"]
            )
        )
    if data.get("resourceType") is not None:
        import capo_medialive.types.reservation_resource_type

        out["resource_type"] = (
            capo_medialive.types.reservation_resource_type._deserialize_json(
                data["resourceType"]
            )
        )
    if data.get("specialFeature") is not None:
        import capo_medialive.types.reservation_special_feature

        out["special_feature"] = (
            capo_medialive.types.reservation_special_feature._deserialize_json(
                data["specialFeature"]
            )
        )
    if data.get("videoQuality") is not None:
        import capo_medialive.types.reservation_video_quality

        out["video_quality"] = (
            capo_medialive.types.reservation_video_quality._deserialize_json(
                data["videoQuality"]
            )
        )
    return out

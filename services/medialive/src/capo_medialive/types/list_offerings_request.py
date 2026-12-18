"""Generated from Smithy shape ``com.amazonaws.medialive#ListOfferingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.max_results


class ListOfferingsRequest(TypedDict, closed=True):
    channel_class: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by channel class, 'STANDARD' or 'SINGLE_PIPELINE'"""
    channel_configuration: NotRequired["capo_medialive.types.__string.__string"]
    """Filter to offerings that match the configuration of an existing channel, e.g. '2345678' (a channel ID)"""
    codec: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by codec, 'AVC', 'HEVC', 'MPEG2', 'AUDIO', 'LINK', or 'AV1'"""
    duration: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by offering duration, e.g. '12'"""
    max_results: NotRequired["capo_medialive.types.max_results.MaxResults"]
    maximum_bitrate: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by bitrate, 'MAX_10_MBPS', 'MAX_20_MBPS', or 'MAX_50_MBPS'"""
    maximum_framerate: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by framerate, 'MAX_30_FPS' or 'MAX_60_FPS'"""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    resolution: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by resolution, 'SD', 'HD', 'FHD', or 'UHD'"""
    resource_type: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by resource type, 'INPUT', 'OUTPUT', 'MULTIPLEX', or 'CHANNEL'"""
    special_feature: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by special feature, 'ADVANCED_AUDIO' or 'AUDIO_NORMALIZATION'"""
    video_quality: NotRequired["capo_medialive.types.__string.__string"]
    """Filter by video quality, 'STANDARD', 'ENHANCED', or 'PREMIUM'"""


# --- restJson1 ser/de ---
def serialize_json(value: ListOfferingsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListOfferingsRequest:
    out: ListOfferingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChannelClass") is not None:
        out["channel_class"] = data["ChannelClass"]
    if data.get("ChannelConfiguration") is not None:
        out["channel_configuration"] = data["ChannelConfiguration"]
    if data.get("Codec") is not None:
        out["codec"] = data["Codec"]
    if data.get("Duration") is not None:
        out["duration"] = data["Duration"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("MaximumBitrate") is not None:
        out["maximum_bitrate"] = data["MaximumBitrate"]
    if data.get("MaximumFramerate") is not None:
        out["maximum_framerate"] = data["MaximumFramerate"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Resolution") is not None:
        out["resolution"] = data["Resolution"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("SpecialFeature") is not None:
        out["special_feature"] = data["SpecialFeature"]
    if data.get("VideoQuality") is not None:
        out["video_quality"] = data["VideoQuality"]
    return out

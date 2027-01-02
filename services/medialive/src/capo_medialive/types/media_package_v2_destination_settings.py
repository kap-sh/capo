"""Generated from Smithy shape ``com.amazonaws.medialive#MediaPackageV2DestinationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_output_usage
    import capo_medialive.types.__string
    import capo_medialive.types.hls_auto_select
    import capo_medialive.types.hls_default


class MediaPackageV2DestinationSettings(TypedDict, closed=True):
    audio_group_id: NotRequired["capo_medialive.types.__string.__string"]
    """Applies only to an output that contains audio. If you want to put several audio encodes into one audio rendition group, decide on a name (ID) for the group. Then in every audio output that you want to belong to that group, enter that ID in this field. Note that this information is part of the HLS specification (not the CMAF specification), but if you include it then MediaPackage will include it in the manifest it creates for the video player."""
    audio_rendition_sets: NotRequired["capo_medialive.types.__string.__string"]
    """Applies only to an output that contains video, and only if you want to associate one or more audio groups to this video. In this field you assign the groups that you create (in the Group ID fields in the various audio outputs). Enter one group ID, or enter a comma-separated list of group IDs. Note that this information is part of the HLS specification (not the CMAF specification), but if you include it then MediaPackage will include it in the manifest it creates for the video player."""
    hls_auto_select: NotRequired["capo_medialive.types.hls_auto_select.HlsAutoSelect"]
    """Specifies whether MediaPackage should set this output as the auto-select rendition in the HLS manifest. YES means this must be the auto-select. NO means this should never be the auto-select. OMIT means MediaPackage decides what to set on this rendition. When you consider all the renditions, follow these guidelines. You can set zero or one renditions to YES. You can set zero or more renditions to NO, but you can't set all renditions to NO. You can set zero, some, or all to OMIT."""
    hls_default: NotRequired["capo_medialive.types.hls_default.HlsDefault"]
    """Specifies whether MediaPackage should set this output as the default rendition in the HLS manifest. YES means this must be the default. NO means this should never be the default. OMIT means MediaPackage decides what to set on this rendition. When you consider all the renditions, follow these guidelines. You can set zero or one renditions to YES. You can set zero or more renditions to NO, but you can't set all renditions to NO. You can set zero, some, or all to OMIT."""
    output_usage: NotRequired[
        "capo_medialive.types.__list_of_output_usage.__listOfOutputUsage"
    ]
    """List of usage tags declaring how this MediaPackage V2 output is used. Currently these are all multiview-related (multiviewPrimaryView, multiviewSecondaryView, multiviewEqualSizeView) and enable multiview validations and augmentations to help ensure proper multiview configuration and compatibility with MediaPackage. Leave empty (the default) if this output has no multiview role. If any video-carrying MediaPackage V2 output in an output group specifies a multiview value, every video-carrying MediaPackage V2 output in the group must also specify a multiview value; place standalone video outputs in a separate output group."""


# --- restJson1 ser/de ---
def _serialize_json(value: MediaPackageV2DestinationSettings) -> dict:
    out: dict = {}
    if "audio_group_id" in value:
        out["audioGroupId"] = value["audio_group_id"]
    if "audio_rendition_sets" in value:
        out["audioRenditionSets"] = value["audio_rendition_sets"]
    if "hls_auto_select" in value:
        import capo_medialive.types.hls_auto_select

        out["hlsAutoSelect"] = capo_medialive.types.hls_auto_select._serialize_json(
            value["hls_auto_select"]
        )
    if "hls_default" in value:
        import capo_medialive.types.hls_default

        out["hlsDefault"] = capo_medialive.types.hls_default._serialize_json(
            value["hls_default"]
        )
    if "output_usage" in value:
        import capo_medialive.types.__list_of_output_usage

        out["outputUsage"] = (
            capo_medialive.types.__list_of_output_usage._serialize_json(
                value["output_usage"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MediaPackageV2DestinationSettings:
    out: MediaPackageV2DestinationSettings = {}  # type: ignore[typeddict-item]
    if data.get("audioGroupId") is not None:
        out["audio_group_id"] = data["audioGroupId"]
    if data.get("audioRenditionSets") is not None:
        out["audio_rendition_sets"] = data["audioRenditionSets"]
    if data.get("hlsAutoSelect") is not None:
        import capo_medialive.types.hls_auto_select

        out["hls_auto_select"] = capo_medialive.types.hls_auto_select._deserialize_json(
            data["hlsAutoSelect"]
        )
    if data.get("hlsDefault") is not None:
        import capo_medialive.types.hls_default

        out["hls_default"] = capo_medialive.types.hls_default._deserialize_json(
            data["hlsDefault"]
        )
    if data.get("outputUsage") is not None:
        import capo_medialive.types.__list_of_output_usage

        out["output_usage"] = (
            capo_medialive.types.__list_of_output_usage._deserialize_json(
                data["outputUsage"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.medialive#MediaPackageGroupSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.media_package_v2_group_settings
    import capo_medialive.types.output_location_ref


class MediaPackageGroupSettings(TypedDict, closed=True):
    destination: NotRequired[
        "capo_medialive.types.output_location_ref.OutputLocationRef"
    ]
    """MediaPackage channel destination."""
    mediapackage_v2_group_settings: NotRequired[
        "capo_medialive.types.media_package_v2_group_settings.MediaPackageV2GroupSettings"
    ]
    """Parameters that apply only if the destination parameter (for the output group) specifies a channelGroup and channelName. Use of these two paramters indicates that the output group is for MediaPackage V2 (CMAF Ingest)."""


# --- restJson1 ser/de ---
def _serialize_json(value: MediaPackageGroupSettings) -> dict:
    out: dict = {}
    if "destination" in value:
        import capo_medialive.types.output_location_ref

        out["destination"] = capo_medialive.types.output_location_ref._serialize_json(
            value["destination"]
        )
    if "mediapackage_v2_group_settings" in value:
        import capo_medialive.types.media_package_v2_group_settings

        out["mediapackageV2GroupSettings"] = (
            capo_medialive.types.media_package_v2_group_settings._serialize_json(
                value["mediapackage_v2_group_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MediaPackageGroupSettings:
    out: MediaPackageGroupSettings = {}  # type: ignore[typeddict-item]
    if data.get("destination") is not None:
        import capo_medialive.types.output_location_ref

        out["destination"] = capo_medialive.types.output_location_ref._deserialize_json(
            data["destination"]
        )
    if data.get("mediapackageV2GroupSettings") is not None:
        import capo_medialive.types.media_package_v2_group_settings

        out["mediapackage_v2_group_settings"] = (
            capo_medialive.types.media_package_v2_group_settings._deserialize_json(
                data["mediapackageV2GroupSettings"]
            )
        )
    return out

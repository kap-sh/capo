"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#CreatePackagingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string
    import capo_mediapackage_vod.types.cmaf_package
    import capo_mediapackage_vod.types.dash_package
    import capo_mediapackage_vod.types.hls_package
    import capo_mediapackage_vod.types.mss_package
    import capo_mediapackage_vod.types.tags


class CreatePackagingConfigurationRequest(TypedDict, closed=True):
    cmaf_package: NotRequired["capo_mediapackage_vod.types.cmaf_package.CmafPackage"]
    dash_package: NotRequired["capo_mediapackage_vod.types.dash_package.DashPackage"]
    hls_package: NotRequired["capo_mediapackage_vod.types.hls_package.HlsPackage"]
    id: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The ID of the PackagingConfiguration."""
    mss_package: NotRequired["capo_mediapackage_vod.types.mss_package.MssPackage"]
    packaging_group_id: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The ID of a PackagingGroup."""
    tags: NotRequired["capo_mediapackage_vod.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePackagingConfigurationRequest) -> dict:
    out: dict = {}
    if "cmaf_package" in value:
        import capo_mediapackage_vod.types.cmaf_package

        out["cmafPackage"] = capo_mediapackage_vod.types.cmaf_package._serialize_json(
            value["cmaf_package"]
        )
    if "dash_package" in value:
        import capo_mediapackage_vod.types.dash_package

        out["dashPackage"] = capo_mediapackage_vod.types.dash_package._serialize_json(
            value["dash_package"]
        )
    if "hls_package" in value:
        import capo_mediapackage_vod.types.hls_package

        out["hlsPackage"] = capo_mediapackage_vod.types.hls_package._serialize_json(
            value["hls_package"]
        )
    if "id" in value:
        out["id"] = value["id"]
    if "mss_package" in value:
        import capo_mediapackage_vod.types.mss_package

        out["mssPackage"] = capo_mediapackage_vod.types.mss_package._serialize_json(
            value["mss_package"]
        )
    if "packaging_group_id" in value:
        out["packagingGroupId"] = value["packaging_group_id"]
    if "tags" in value:
        import capo_mediapackage_vod.types.tags

        out["tags"] = capo_mediapackage_vod.types.tags._serialize_json(value["tags"])
    return out

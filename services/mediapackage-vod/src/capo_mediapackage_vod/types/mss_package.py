"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#MssPackage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__integer
    import capo_mediapackage_vod.types.__list_of_mss_manifest
    import capo_mediapackage_vod.types.mss_encryption


class MssPackage(TypedDict, closed=True):
    encryption: NotRequired["capo_mediapackage_vod.types.mss_encryption.MssEncryption"]
    mss_manifests: NotRequired[
        "capo_mediapackage_vod.types.__list_of_mss_manifest.__listOfMssManifest"
    ]
    """A list of MSS manifest configurations."""
    segment_duration_seconds: NotRequired[
        "capo_mediapackage_vod.types.__integer.__integer"
    ]
    """The duration (in seconds) of each segment."""


# --- restJson1 ser/de ---
def _serialize_json(value: MssPackage) -> dict:
    out: dict = {}
    if "encryption" in value:
        import capo_mediapackage_vod.types.mss_encryption

        out["encryption"] = capo_mediapackage_vod.types.mss_encryption._serialize_json(
            value["encryption"]
        )
    if "mss_manifests" in value:
        import capo_mediapackage_vod.types.__list_of_mss_manifest

        out["mssManifests"] = (
            capo_mediapackage_vod.types.__list_of_mss_manifest._serialize_json(
                value["mss_manifests"]
            )
        )
    if "segment_duration_seconds" in value:
        out["segmentDurationSeconds"] = value["segment_duration_seconds"]
    return out


def _deserialize_json(data: dict) -> MssPackage:
    out: MssPackage = {}  # type: ignore[typeddict-item]
    if data.get("encryption") is not None:
        import capo_mediapackage_vod.types.mss_encryption

        out["encryption"] = (
            capo_mediapackage_vod.types.mss_encryption._deserialize_json(
                data["encryption"]
            )
        )
    if data.get("mssManifests") is not None:
        import capo_mediapackage_vod.types.__list_of_mss_manifest

        out["mss_manifests"] = (
            capo_mediapackage_vod.types.__list_of_mss_manifest._deserialize_json(
                data["mssManifests"]
            )
        )
    if data.get("segmentDurationSeconds") is not None:
        out["segment_duration_seconds"] = data["segmentDurationSeconds"]
    return out

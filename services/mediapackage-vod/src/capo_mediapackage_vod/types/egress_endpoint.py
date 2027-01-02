"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#EgressEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string


class EgressEndpoint(TypedDict, closed=True):
    packaging_configuration_id: NotRequired[
        "capo_mediapackage_vod.types.__string.__string"
    ]
    """The ID of the PackagingConfiguration being applied to the Asset."""
    status: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The current processing status of the asset used for the packaging configuration. The status can be either QUEUED, PROCESSING, PLAYABLE, or FAILED. Status information won't be available for most assets ingested before 2021-09-30."""
    url: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The URL of the parent manifest for the repackaged Asset."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EgressEndpoint:
    out: EgressEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("packagingConfigurationId") is not None:
        out["packaging_configuration_id"] = data["packagingConfigurationId"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out

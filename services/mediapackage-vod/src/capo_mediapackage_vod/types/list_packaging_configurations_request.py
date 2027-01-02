"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#ListPackagingConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string
    import capo_mediapackage_vod.types.max_results


class ListPackagingConfigurationsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_mediapackage_vod.types.max_results.MaxResults"]
    """Upper bound on number of records to return."""
    next_token: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """A token used to resume pagination from the end of a previous request."""
    packaging_group_id: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """Returns MediaPackage VOD PackagingConfigurations associated with the specified PackagingGroup."""


# --- restJson1 ser/de ---
def _serialize_json(value: ListPackagingConfigurationsRequest) -> dict:
    out: dict = {}
    return out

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
def serialize_json(value: ListPackagingConfigurationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPackagingConfigurationsRequest:
    out: ListPackagingConfigurationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PackagingGroupId") is not None:
        out["packaging_group_id"] = data["PackagingGroupId"]
    return out
